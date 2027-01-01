"""Command line: ushaos [--fixture STATE --root DIR] <command>.

Planning is always read-only. Changing a live system requires Linux, root, a
compatible Fedora KDE install and an explicit --yes. Development runs use
--fixture/--root and never touch the host.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

from . import __version__
from . import apply as tx
from . import kconfig
from . import plan as planner
from .hardware import capabilities
from .manifest import ManifestError, list_profiles, load_profile
from .probe import FixtureProbe, LiveProbe

DEFAULT_MANIFESTS = Path(__file__).resolve().parent.parent / "manifests"


def _context(args):
    if args.fixture:
        if not args.root:
            sys.exit("--fixture requires --root (a disposable fixture filesystem)")
        probe = FixtureProbe(Path(args.fixture), Path(args.root))
        return probe, tx.FixtureBackend(probe, Path(args.fixture)), False
    return LiveProbe(), tx.DnfBackend(), True


def _guard_live(args, live: bool) -> None:
    if not live:
        return
    if sys.platform != "linux" or os.geteuid() != 0:
        sys.exit("refusing: changing a live system needs root on the Fedora target (use --fixture for development)")
    if not args.yes:
        sys.exit("refusing: pass --yes to change this system (run 'plan' first to review)")


def _applied_profile(probe) -> str | None:
    try:
        state = json.loads(probe.read_file(planner.STATE_PATH) or "{}")
    except (ValueError, OSError):
        return None
    prof = state.get("profile") if isinstance(state, dict) else None
    return prof if isinstance(prof, str) and prof else None


def _boot_health(args, probe, backend, live: bool) -> int:
    """Backlog 45: judge this boot, keep the count, roll back on the limit."""
    from . import health
    if args.max_failures < 1:
        print("--max-failures: at least 1", file=sys.stderr)
        return 2
    if live and (sys.platform != "linux" or os.geteuid() != 0):
        sys.exit("refusing: boot-health needs root on the Fedora target")
    complete = [t for t in tx.list_transactions(probe)
                if json.loads((t / "journal.json").read_text(encoding="utf-8"))["status"] == "complete"]
    latest = complete[-1] if complete else None
    healthy = health.run_checks(probe.path("/"), log=print)
    try:
        state = json.loads(probe.read_file(health.STATE_PATH) or "{}")
    except ValueError:
        state = {}  # unreadable: start over from the current transaction
    state, action = health.decide(state if isinstance(state, dict) else {},
                                  latest.name if latest else None, healthy, args.max_failures)
    tx.atomic_write(probe.path(health.STATE_PATH), json.dumps(state, sort_keys=True).encode(), 0o644)
    print(f"boot {'healthy' if healthy else 'unhealthy'}: {action}"
          + (f" ({state['failures']} of {args.max_failures})" if action == "counting" else ""))
    if action != "rollback":
        return 0 if healthy else 1
    print(f"rolling back {latest.name}: it failed {args.max_failures} boots in a row")
    try:
        with tx.exclusive(probe, args.wait, log=lambda line: print(line, flush=True)):
            tx.rollback(latest, probe, backend, log=lambda line: print(line, flush=True))
    except tx.ApplyError as e:  # counted again from the next boot; no reboot loop
        print(f"rollback failed: {e}", file=sys.stderr)
        return 1
    if args.reboot and live:
        import subprocess
        subprocess.run(["systemctl", "reboot"], check=False)
    return 1


def main(argv=None) -> int:
    try:
        return _main(argv)
    except tx.ApplyError as e:
        print(f"error: {e}", file=sys.stderr)
        return 4


def _main(argv) -> int:
    ap = argparse.ArgumentParser(prog="ushaos", description="Deterministic Fedora KDE transformation")
    ap.add_argument("--version", action="version", version=__version__)
    ap.add_argument("--manifests", type=Path, default=DEFAULT_MANIFESTS)
    ap.add_argument("--fixture", help="fixture state.json (development only)")
    ap.add_argument("--root", help="fixture filesystem root (development only)")
    ap.add_argument("--no-hardware", action="store_true",
                    help="plan for no particular machine (image builds); hardware-conditional "
                         "packages are left to the first plan on the real machine")
    ap.add_argument("--wait", type=float, default=0, metavar="SECONDS",
                    help="queue behind a running UshaOS change for up to SECONDS instead of failing")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("status", help="what UshaOS is doing now (read-only)")
    st = sub.add_parser("storage", help="estimate, compress or verify one file through a compression "
                                        "provider; the original is never changed (ADR 0015)")
    st.add_argument("operation", choices=["estimate", "compress", "verify"])
    st.add_argument("file", type=Path)
    st.add_argument("--json", action="store_true")
    st.add_argument("--providers", type=Path, help=argparse.SUPPRESS)  # fixture registrations in tests
    sub.add_parser("profiles", help="list available profiles")
    sub.add_parser("hardware", help="show discovered capabilities")
    dv = sub.add_parser("devices", help="PCI and Hyper-V devices, their kernel drivers, and the ones without one")
    dv.add_argument("--sysfs", default="/sys", help=argparse.SUPPRESS)  # fixture trees in tests
    ru = sub.add_parser("run", help="start a program with a priority and limits: run [--priority P] "
                                     "[--memory SIZE] [--cpus N] [--cpu-set LIST] -- COMMAND")
    ru.add_argument("--priority", default="normal", choices=["background", "low", "normal", "high"])
    ru.add_argument("--memory", help="hard memory limit, e.g. 4G or 50%%")
    ru.add_argument("--cpus", help="CPU time, in CPUs, e.g. 2 or 0.5")
    ru.add_argument("--cpu-set", help="only these CPUs, e.g. 0-3")
    ru.add_argument("--dry-run", action="store_true", help="print the command instead of running it")
    ru.add_argument("command", nargs=argparse.REMAINDER)
    vf = sub.add_parser("verify", help="packaged files changed since install, without the expected edits (read-only)")
    vf.add_argument("--from", dest="rpm_output", type=Path, help=argparse.SUPPRESS)  # saved rpm -Va output
    vf.add_argument("--quick", action="store_true",
                    help="skip file digests: size, mode, owner and missing files only (minutes faster)")
    fe = sub.add_parser("features", help="opt-in features of a profile: NAME on|off")
    fe.add_argument("--profile", default=None, help="default: the applied profile, else desktop")
    for name in ("plan", "apply"):
        p = sub.add_parser(name, help=f"{name} a profile" + (" (dry run)" if name == "plan" else ""))
        p.add_argument("--profile", default=None, help="default: the applied profile, else desktop")
        p.add_argument("--json", action="store_true")
        p.add_argument("--enable", action="append", default=[], metavar="FEATURE",
                       help="enable an opt-in feature (e.g. lexe); remembered once applied")
        p.add_argument("--disable", action="append", default=[], metavar="FEATURE")
        if name == "apply":
            p.add_argument("--yes", action="store_true")
            p.add_argument("--confirm", type=int, metavar="MINUTES",
                           help="roll back automatically unless `ushaos confirm` runs within MINUTES")
    hi = sub.add_parser("history", help="list transactions, or what one changed")
    hi.add_argument("transaction", nargs="?")
    rb = sub.add_parser("rollback", help="undo a transaction (default: latest)")
    rb.add_argument("transaction", nargs="?")
    rb.add_argument("--yes", action="store_true")
    rb.add_argument("--if-unconfirmed", action="store_true",
                    help="only if the transaction still awaits `ushaos confirm` (the apply --confirm timer)")
    cf = sub.add_parser("confirm", help="keep a transaction applied with --confirm (default: latest)")
    cf.add_argument("transaction", nargs="?")
    bh = sub.add_parser("boot-health", help="run the boot health checks; roll back a transaction "
                        "that keeps failing boots (the ushaos-boot-health service)")
    bh.add_argument("--max-failures", type=int, default=3, metavar="N")
    bh.add_argument("--reboot", action="store_true", help="reboot after a rollback")
    rv = sub.add_parser("revert", help="undo every UshaOS transaction: back to plain Fedora")
    rv.add_argument("--yes", action="store_true")
    sw = sub.add_parser("switch", help="change profile: revert to plain Fedora, then apply PROFILE")
    sw.add_argument("profile")
    sw.add_argument("--enable", action="append", default=[], metavar="FEATURE")
    sw.add_argument("--disable", action="append", default=[], metavar="FEATURE")
    sw.add_argument("--yes", action="store_true")
    de = sub.add_parser("desktop", help="Chameleon: list desktop environments, or switch the default "
                        "login session to kde, gnome or sway (i3-style); installs it on demand (ADR 0020)")
    de.add_argument("name", nargs="?")
    de.add_argument("--remove", action="store_true", help="remove NAME (not the default, not kde)")
    de.add_argument("--yes", action="store_true")
    rs = sub.add_parser("restore", help="list restore points, or undo the system's changes since one (ADR 0021)")
    rs.add_argument("number", nargs="?", type=int)
    rs.add_argument("--yes", action="store_true")
    sub.add_parser("mcp", help="read-only MCP server on stdio (plan, hardware, history, profiles)")
    args = ap.parse_args(argv)

    if args.cmd == "profiles":
        print("\n".join(list_profiles(args.manifests)))
        return 0

    if args.cmd == "storage":
        from . import storage
        try:
            res = storage.run(args.operation, args.file, args.providers or storage.PROVIDER_DIR)
        except storage.StorageError as e:
            print(json.dumps({"error": str(e), "code": e.code}) if args.json else str(e))
            return e.code
        print(json.dumps(res, sort_keys=True) if args.json else storage.describe(args.operation, res))
        return 0

    if args.cmd == "run":
        from . import run
        command = args.command[1:] if args.command[:1] == ["--"] else args.command
        try:
            argv = run.build_argv(command, priority=args.priority, memory=args.memory,
                                  cpus=args.cpus, cpu_set=args.cpu_set)
        except run.RunError as e:
            print(f"run: {e}", file=sys.stderr)
            return 2
        if args.dry_run:
            import shlex
            print(shlex.join(argv))
            return 0
        os.execvp(argv[0], argv)

    probe, backend, live = _context(args)
    if getattr(args, "profile", "") is None:
        # An edition's system keeps planning against its own profile: a bare
        # `ushaos plan` on a server must not plan the desktop.
        args.profile = _applied_profile(probe) or "desktop"

    if args.cmd == "mcp":
        from . import mcp
        # A fresh probe per call, so answers follow the system as it changes.
        mcp.serve(sys.stdin, sys.stdout, lambda: _context(args)[0], args.manifests)
        return 0

    if args.cmd == "hardware":
        print("\n".join(capabilities(probe.hardware_raw())) or "(none)")
        return 0

    if args.cmd == "devices":
        from . import devices
        found = devices.scan(Path(args.sysfs))
        print(devices.report(found, Path(args.sysfs)))
        return 1 if any(d.needs_attention for d in found) else 0

    if args.cmd == "verify":
        from . import verify
        if args.rpm_output:
            text = args.rpm_output.read_text(encoding="utf-8", errors="replace")
        elif live:
            import subprocess
            try:  # rpm exits 1 whenever anything differs, so its status says nothing here
                text = subprocess.run(["rpm", "-Va", "--nodeps", "--noscripts"] + (["--nofiledigest"] if args.quick else []), capture_output=True,
                                      text=True, errors="replace").stdout
            except OSError as e:
                print(f"verify: cannot run rpm: {e}", file=sys.stderr)
                return 2
        else:
            print("verify: no rpm database in a fixture; pass a saved rpm -Va output", file=sys.stderr)
            return 2
        mounts = None
        if live and not args.rpm_output:
            try:
                mounts = verify.parse_mountinfo(Path("/proc/self/mountinfo").read_text(encoding="utf-8"))
            except OSError:
                mounts = None  # unknown: permission changes stay unexpected
        groups = verify.classify(verify.parse(text), verify.ushaos_paths(probe.path(tx.TX_DIR)), mounts)
        print(verify.report(groups))
        return 1 if groups["unexpected"] else 0

    if args.cmd == "features":
        try:
            profile = load_profile(args.manifests, args.profile)
        except ManifestError as e:
            print(f"manifest error: {e}", file=sys.stderr)
            return 2
        enabled = set(planner.build(profile, probe, hardware=not args.no_hardware).features)
        offered = set(planner.FEATURE_REQUIRES) | {c.capability[len("feature."):] for c in profile.conditionals
                                                  if c.capability.startswith("feature.")}
        for name in sorted(offered):
            print(f"{name} {'on' if name in enabled else 'off'}")
        return 0

    if args.cmd == "apply" and args.confirm is not None and not 1 <= args.confirm <= 1440:
        print("--confirm: 1 to 1440 minutes", file=sys.stderr)
        return 2

    session = None
    if args.cmd == "desktop":
        args.profile = _applied_profile(probe) or "desktop"
        raw = probe.read_file(planner.LOGIN_CONF)
        default = kconfig.get(raw.decode("utf-8") if raw is not None else "", "Greeter", "PreselectedSession")
        on = set(json.loads(probe.read_file(planner.STATE_PATH) or b"{}").get("features", []))
        name = {"i3": "sway"}.get(args.name, args.name)
        if name is None:
            for n, (feature, sfile) in planner.DESKTOPS.items():
                state = "installed" if feature is None or feature in on else "available (downloads on demand)"
                mark = "  (default)" if sfile == default or (n == "kde" and not default) else ""
                print(f"{n:6} {state}{mark}")
            return 0
        if name not in planner.DESKTOPS:
            print(f"unknown desktop {args.name!r}; choose one of: {', '.join(planner.DESKTOPS)} (i3 is sway)",
                  file=sys.stderr)
            return 2
        if args.name == "i3":
            print("i3 is X11-only; UshaOS offers Sway, its Wayland twin with the same configuration (ADR 0020)")
        feature, sfile = planner.DESKTOPS[name]
        if args.remove:
            if feature is None or sfile == default:
                print(f"refusing: {name} is {'the base' if feature is None else 'the default'}; "
                      "switch to another desktop first", file=sys.stderr)
                return 2
            args.enable, args.disable = [], [feature]
        else:
            args.enable, args.disable, session = ([feature] if feature else []), [], sfile
        args.cmd, args.json, args.confirm = "apply", False, None

    if args.cmd in ("plan", "apply"):
        try:
            profile = load_profile(args.manifests, args.profile)
        except ManifestError as e:
            print(f"manifest error: {e}", file=sys.stderr)
            return 2
        p = planner.build(profile, probe, set(args.enable), set(args.disable),
                          hardware=not args.no_hardware, session=session)
        print(json.dumps(p.to_dict(), indent=2, sort_keys=True) if args.json else planner.summary(p))
        if p.errors:
            return 3
        if args.cmd == "apply":
            if not p.actions:
                return 0
            _guard_live(args, live)
            with tx.exclusive(probe, args.wait, log=lambda line: print(line, flush=True)):
                try:
                    path = tx.apply(p, probe, backend)
                except Exception as e:
                    # Never leave a change half done (first human boot, backlog 49):
                    # undo what this transaction managed before it failed.
                    failed = getattr(e, "transaction", None)
                    if failed is None:
                        raise
                    print(f"apply failed: {e}; undoing the part already done", file=sys.stderr)
                    try:
                        tx.rollback(failed, probe, backend, log=lambda line: print(line, flush=True))
                    except Exception as undo:
                        print(f"could not undo it ({undo}); run `ushaos rollback {failed.name}`",
                              file=sys.stderr)
                        return 5  # distinct: the system is NOT back where it was
                    print(f"undone: transaction {failed.name} rolled back; nothing changed", file=sys.stderr)
                    return 1
                if args.confirm is not None:
                    try:
                        cmd = tx.require_confirmation(path, args.confirm, live)
                    except tx.ApplyError as e:
                        print(f"{e}; rolling back now", file=sys.stderr)
                        tx.rollback(path, probe, backend, log=lambda line: print(line, flush=True))
                        return 1
            print(f"applied; transaction {path.name}")
            steps = json.loads((path / "journal.json").read_text(encoding="utf-8"))["steps"]
            if kept := sorted({k for s in steps for k in s.get("kept", [])}):
                print(f"kept, still needed by other software: {' '.join(kept)}"
                      "\nnote: the feature's software source was removed, so these get no updates from it")
            if args.confirm is not None:
                print(f"run `ushaos confirm` within {args.confirm} min to keep it; otherwise: {cmd}")
        return 0

    if args.cmd == "status":
        running = [t for t in tx.list_transactions(probe)
                   if json.loads((t / "journal.json").read_text(encoding="utf-8"))["status"]
                   in ("running", "rolling-back")]
        who = tx.holder(probe)
        if not who and not running:
            print("idle")
        for t in running:
            j = json.loads((t / "journal.json").read_text(encoding="utf-8"))
            done = sum(1 for s in j["steps"] if s.get("done"))
            if who:
                print(f"{j['status']} {t.name}: {done} of {len(j['steps'])} steps done so far")
            else:  # nobody holds the lock: the run was interrupted
                print(f"interrupted {t.name} ({j['status']}, {done} of {len(j['steps'])} steps): "
                      f"run `ushaos rollback {t.name}` to undo it")
        if who:
            print(f"busy: {who}")
        return 0

    if args.cmd == "history" and args.transaction:
        t = next((t for t in tx.list_transactions(probe) if t.name == args.transaction), None)
        if t is None:
            print("no such transaction", file=sys.stderr)
            return 1
        j = json.loads((t / "journal.json").read_text(encoding="utf-8"))
        print(f"{t.name}  {j['status']}  profile={j['profile']}")
        for step in j["steps"]:  # after VyOS `compare`: what this transaction changed
            if step["op"] == "delete":
                what = f"{step['path']} (deleted)"
            elif "path" in step:
                what = f"{step['path']} ({'changed' if step.get('existed') else 'created'})"
            else:
                what = " ".join(step.get("added", step.get("packages", [])))
                if step.get("removed") and step["op"] == "install":
                    what += f" (also removed: {' '.join(step['removed'])})"
                if step.get("kept"):
                    what += f" (kept, still needed: {' '.join(step['kept'])})"
            print(f"{step['op']:8} {what}{'' if step.get('done') else '  [not done]'}")
        return 0

    if args.cmd == "history":
        for t in tx.list_transactions(probe):
            j = json.loads((t / "journal.json").read_text(encoding="utf-8"))
            print(f"{t.name}  {j['status']:12} profile={j['profile']} steps={len(j['steps'])}")
        if live and (points := tx.restore_points()):
            print("\nrestore points (undo with `ushaos restore NUMBER`):")
            print(points, end="")
        return 0

    if args.cmd == "restore":
        if not live:
            print("restore points exist only on a live btrfs system (snapper), not in a fixture", file=sys.stderr)
            return 1
        listing = tx.restore_points()
        if listing is None:
            print("no restore points: this system has none configured (not btrfs, or restore-points is off)",
                  file=sys.stderr)
            return 1
        if args.number is None:
            print(listing, end="")
            return 0
        _guard_live(args, live)
        with tx.exclusive(probe, args.wait, log=lambda line: print(line, flush=True)):
            tx.restore(args.number)
        print(f"restored the system to restore point {args.number}; files in /home were not touched")
        return 0

    if args.cmd == "boot-health":
        return _boot_health(args, probe, backend, live)

    if args.cmd in ("rollback", "confirm"):
        txs = tx.list_transactions(probe)
        target = next((t for t in txs if t.name == args.transaction), None) if args.transaction else (txs[-1] if txs else None)
        if target is None:
            print("no such transaction", file=sys.stderr)
            return 1
        if args.cmd == "confirm":
            if live and (sys.platform != "linux" or os.geteuid() != 0):
                sys.exit("refusing: confirming a transaction needs root on the Fedora target")
            print(f"kept {target.name}" if tx.confirm(target, live) else f"{target.name} needs no confirmation")
            return 0
        if args.if_unconfirmed and not tx.unconfirmed(target):
            print(f"{target.name} was confirmed; nothing to roll back")
            return 0
        _guard_live(args, live)
        with tx.exclusive(probe, args.wait, log=lambda line: print(line, flush=True)):
            tx.rollback(target, probe, backend, log=lambda line: print(line, flush=True))
        return 0

    if args.cmd == "switch":
        try:
            profile = load_profile(args.manifests, args.profile)
        except ManifestError as e:
            print(f"manifest error: {e}", file=sys.stderr)
            return 2
        # Check the target before changing anything. The features it would keep
        # (remembered, enabled, minus disabled) survive the revert explicitly.
        first = planner.build(profile, probe, set(args.enable), set(args.disable),
                              hardware=not args.no_hardware)
        if first.errors:
            print(planner.summary(first))
            return 3
        _guard_live(args, live)
        with tx.exclusive(probe, args.wait, log=lambda line: print(line, flush=True)):
            # Interrupted after this point, the system is plain Fedora: safe, and
            # running switch again finishes the change.
            tx.revert(probe, backend, log=lambda line: print(line, flush=True))
            p = planner.build(profile, probe, set(first.features), hardware=not args.no_hardware)
            print(planner.summary(p))
            if p.errors:
                print("left on plain Fedora: the profile no longer fits after the revert", file=sys.stderr)
                return 3
            path = tx.apply(p, probe, backend) if p.actions else None
        print(f"switched to {profile.id}" + (f"; transaction {path.name}" if path else ""))
        return 0

    if args.cmd == "revert":
        _guard_live(args, live)
        with tx.exclusive(probe, args.wait, log=lambda line: print(line, flush=True)):
            done = tx.revert(probe, backend, log=lambda line: print(line, flush=True))
        print("reverted to plain Fedora" if done else "nothing to revert")
        return 0
    return 1
