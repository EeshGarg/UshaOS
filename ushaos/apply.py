"""Transactional apply with journal, configuration backup and rollback.

Every transaction gets a directory under /var/lib/ushaos/transactions/ holding
backups of each file it touches and a journal of the steps that completed.
The journal is rewritten atomically after every step, so an interrupted run can
still be rolled back up to the last completed step.
"""

from __future__ import annotations

import contextlib
import json
import os
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

from . import kconfig
from .plan import STATE_PATH, TX_DIR, Plan
from .probe import FixtureProbe, Probe

LOCK_PATH = "/var/lib/ushaos/lock"


class ApplyError(RuntimeError):
    pass


def tmp_path(path: Path) -> Path:
    return path.with_name(f".{path.name}.ushaos-tmp")


def atomic_write(path: Path, data: bytes, mode: int | None = None) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = tmp_path(path)
    with open(tmp, "wb") as fh:
        fh.write(data)
        fh.flush()
        os.fsync(fh.fileno())
    if mode is not None:
        os.chmod(tmp, mode)
    replace(tmp, path)


def replace(src: Path, dst: Path, tries: int = 8) -> None:
    """os.replace. On Windows only, retry briefly: a scanner or indexer holding
    the target open makes the rename fail with "Access is denied" for a moment
    (soak run 8ecccdd on a worker). Elsewhere a failure is raised at once."""
    for i in range(tries):
        try:
            os.replace(src, dst)
            return
        except PermissionError:
            if os.name != "nt" or i == tries - 1:
                raise
            time.sleep(0.05 * 2 ** i)  # at most about 6 s in all


class DnfBackend:
    """RPMs through dnf; "flatpak:" entries through flatpak, system-wide."""

    def _run(self, tool: str, args: list[str]) -> None:
        r = subprocess.run([tool, *args], check=False)
        if r.returncode != 0:
            raise ApplyError(f"{tool} {' '.join(args[:1])} failed with exit code {r.returncode}")

    @staticmethod
    def _split(pkgs):
        flat = [p[len("flatpak:"):] for p in pkgs if p.startswith("flatpak:")]
        return [p for p in pkgs if not p.startswith("flatpak:")], flat

    # dnf5 rejects "--" after the subcommand; option injection is instead
    # prevented by manifest validation (package names and Flatpak IDs cannot
    # start with "-"; runtime refs come from flatpak's own listing).
    def install(self, pkgs):
        rpms, flat = self._split(pkgs)
        if rpms:  # first: flatpak itself, or a repository it needs, may be among them
            self._run("dnf", ["install", "-y", *rpms])
        if flat:
            self._run("flatpak", ["install", "--system", "--noninteractive", "-y", "flathub", *flat])

    def remove(self, pkgs):
        rpms, flat = self._split(pkgs)
        if flat:  # before dnf: removing flatpak itself would strand them
            self._run("flatpak", ["uninstall", "--system", "--noninteractive", "-y", *flat])
        # dnf refuses imported signing keys (gpg-pubkey-VERSION-RELEASE); rpm
        # removes them, or rpmkeys on rpm versions that manage keys separately.
        keys = [p for p in rpms if p.startswith("gpg-pubkey-")]
        rpms = [p for p in rpms if p not in keys]
        if rpms:
            self._run("dnf", ["remove", "-y", *rpms])
        if keys:
            try:
                self._run("rpm", ["-e", *keys])
            except ApplyError:
                for k in keys:  # gpg-pubkey-<keyid>-<release>
                    self._run("rpmkeys", ["--delete", k[len("gpg-pubkey-"):].rsplit("-", 1)[0]])

    def remove_unneeded(self, pkgs):
        """Remove only packages nothing else still requires: `dnf remove`
        would take their dependents too (a desktop, on the first human boot)."""
        rpms, flat = self._split(pkgs)
        def free(names):
            return subprocess.run(["rpm", "-e", "--test", *names], check=False,
                                  capture_output=True).returncode == 0
        if rpms and not free(rpms):
            # Grow the removable set: packages free on their own first, then any
            # that becomes free together with them (a dependency of one of them).
            ok = [p for p in rpms if free([p])]
            grown = True
            while grown:
                grown = False
                for p in [p for p in rpms if p not in ok]:
                    if free([*ok, p]):
                        ok.append(p)
                        grown = True
            rpms = ok
        if go := [f"flatpak:{f}" for f in flat] + rpms:
            self.remove(go)


class FixtureBackend:
    """Simulates dnf against a FixtureProbe and persists its state file."""

    def __init__(self, probe: FixtureProbe, state_file: Path):
        self.probe, self.state_file = probe, Path(state_file)

    def _save(self, pkgs):
        self.probe.save_packages(pkgs)
        atomic_write(self.state_file, json.dumps(self.probe.state, indent=2, sort_keys=True).encode())

    def install(self, pkgs):
        self._save(self.probe.installed_packages() | set(pkgs))

    def remove(self, pkgs):
        self._save(self.probe.installed_packages() - set(pkgs))

    def remove_unneeded(self, pkgs):  # a fixture's "needed" list stands in for rpm's dependency check
        self.remove(set(pkgs) - set(self.probe.state.get("needed", [])))


@contextlib.contextmanager
def exclusive(probe: Probe, wait: float = 0, log=lambda line: None):
    """One apply/rollback at a time. OS-level locks vanish with the process,
    so a crashed run never leaves a stale lock behind. With `wait`, a change
    queues behind the running one for up to that many seconds instead of
    failing (first human boot: two package jobs collided). The holder writes
    what it is doing into the lock file, for the waiter and `ushaos status`."""
    path = probe.path(LOCK_PATH)
    path.parent.mkdir(parents=True, exist_ok=True)
    fh = open(path, "a+b")

    def take() -> bool:
        try:
            if os.name == "posix":
                import fcntl
                fcntl.flock(fh, fcntl.LOCK_EX | fcntl.LOCK_NB)
            else:
                import msvcrt
                fh.seek(0)
                msvcrt.locking(fh.fileno(), msvcrt.LK_NBLCK, 1)
            return True
        except OSError:
            return False
    try:
        deadline = time.monotonic() + wait
        if not take():
            if wait <= 0:
                raise ApplyError("another UshaOS transaction is in progress")
            log(f"waiting for another UshaOS change to finish: {holder(probe) or 'unknown'}")
            while not take():
                if time.monotonic() >= deadline:
                    raise ApplyError(f"another UshaOS transaction is still in progress after {wait:g} s")
                time.sleep(0.25)
        if os.name == "posix":  # Windows locks byte 0 of the file, so it is left as is there
            fh.seek(0)
            fh.truncate()
            fh.write(f"{os.getpid()} {_now()} {' '.join(sys.argv[1:])[:200]}\n".encode())
            fh.flush()
        yield
    finally:
        if os.name == "posix":
            try:
                fh.truncate(0)
            except OSError:
                pass
        fh.close()


def holder(probe: Probe) -> str:
    """Who holds the transaction lock, as the holder recorded it ("" if no one)."""
    try:
        text = probe.path(LOCK_PATH).read_text(encoding="utf-8", errors="replace").strip()
    except OSError:
        return ""
    pid = text.split(" ", 1)[0]
    # A holder killed outright leaves its line behind; only a live process holds the lock.
    if os.name == "posix" and pid.isdigit() and not Path(f"/proc/{pid}").exists() and Path("/proc/self").exists():
        return ""
    return text


def _now() -> str:
    """Transaction timestamp. SOURCE_DATE_EPOCH (the reproducible-builds
    convention) pins it, so an image build journals identical bytes."""
    epoch = os.environ.get("SOURCE_DATE_EPOCH", "")
    when = (datetime.fromtimestamp(int(epoch), timezone.utc) if epoch.isascii() and epoch.isdigit()
            else datetime.now(timezone.utc))
    return when.strftime("%Y%m%dT%H%M%S%fZ")


def apply(plan: Plan, probe: Probe, backend) -> Path:
    if plan.errors:
        raise ApplyError("plan has compatibility errors; refusing to apply")
    tx = probe.path(f"{TX_DIR}/{_now()}-{plan.id}")
    tx.parent.mkdir(parents=True, exist_ok=True)
    try:
        tx.mkdir()
    except FileExistsError:  # only possible with a pinned SOURCE_DATE_EPOCH
        raise ApplyError(f"transaction {tx.name} already exists; unset SOURCE_DATE_EPOCH") from None
    (tx / "backup").mkdir()
    journal = {"plan_id": plan.id, "profile": plan.profile, "status": "running", "steps": []}

    def save():
        atomic_write(tx / "journal.json", json.dumps(journal, indent=2).encode())

    def backup(path: str) -> dict:
        cur = probe.path(path)
        if cur.is_symlink():  # only the identity replaces one (/etc/os-release); restore the link itself
            return {"existed": True, "link": os.readlink(cur)}
        if not cur.is_file():
            # Directories apply creates for a new file go again on rollback.
            created = []
            for parent in cur.parents:
                if parent == probe.root or parent.exists():
                    break
                created.append("/" + parent.relative_to(probe.root).as_posix())
            return {"existed": False, "created_dirs": created}
        name = f"{len(journal['steps']):03d}"
        atomic_write(tx / "backup" / name, cur.read_bytes())
        return {"existed": True, "backup": name, "mode": cur.stat().st_mode & 0o777}

    save()
    try:
        for a in [x for x in plan.actions if x["op"] != "state"] + [None]:
            if a is None:  # finally record state; journaled like any file so rollback restores it
                a = {"op": "file", "path": STATE_PATH, "mode": "0644", "content": json.dumps(
                    {"profile": plan.profile, "plan_id": plan.id, "managed_packages": plan.managed,
                     "features": plan.features, "disabled_features": plan.disabled},
                    indent=2, sort_keys=True)}
            op = a["op"]
            if op in ("install", "remove"):
                # The installed set is journaled before dnf runs, so a crash
                # after dnf but before the delta is recorded loses nothing.
                before = probe.installed_packages()
                step = {"op": op, "packages": a["packages"], "before": sorted(before)}
            elif op in ("file", "kde", "delete"):
                step = {"op": op, "path": a["path"], **backup(a["path"])}
            else:
                raise ApplyError(f"unknown action {op!r}")
            # Journal intent before acting: a crash mid-step still leaves it rollbackable.
            step["done"] = False
            journal["steps"].append(step)
            save()
            if op in ("install", "remove"):
                if op == "install":
                    backend.install(a["packages"])
                elif a.get("unneeded_only"):
                    backend.remove_unneeded(a["packages"])
                else:
                    backend.remove(a["packages"])
                after = probe.installed_packages()
                # dnf adds dependencies and may remove dependents: record the real delta.
                step["added"], step["removed"] = sorted(after - before), sorted(before - after)
                if a.get("unneeded_only") and (kept := sorted(set(a["packages"]) & after)):
                    step["kept"] = kept  # still needed by other software
            elif op == "file":
                atomic_write(probe.path(a["path"]), a["content"].encode(), int(a["mode"], 8))
            elif op == "delete":
                probe.path(a["path"]).unlink(missing_ok=True)
            else:
                target = probe.path(a["path"])
                text = target.read_text(encoding="utf-8") if target.is_file() else ""
                atomic_write(target, kconfig.set_value(text, a["group"], a["key"], a["value"]).encode(), 0o644)
            step["done"] = True
            save()
        journal["packages_after"] = sorted(probe.installed_packages())
        journal["status"] = "complete"
    except Exception as e:
        journal["status"] = "failed"
        journal["error"] = str(e)
        e.transaction = tx  # so the caller can undo the part that was done
        raise
    finally:
        save()
    return tx


SNAPPER = ["snapper", "-c", "root"]  # restore points (ADR 0021)


def restore_points() -> str | None:
    """The root's before/after snapshot pairs, as snapper lists them; None
    when this system has none configured (not btrfs, feature off)."""
    if not Path("/etc/snapper/configs/root").exists():
        return None
    r = subprocess.run([*SNAPPER, "list", "--type", "pre-post"], capture_output=True, text=True, check=False)
    return r.stdout if r.returncode == 0 else None


def restore(number: int) -> None:
    """Undo every root change made since snapshot NUMBER (snapper undochange);
    /home is a separate subvolume and is not touched."""
    r = subprocess.run([*SNAPPER, "undochange", f"{number}..0"], check=False)
    if r.returncode != 0:
        raise ApplyError(f"snapper undochange {number}..0 failed (exit {r.returncode})")


def list_transactions(probe: Probe) -> list[Path]:
    d = probe.path(TX_DIR)
    return sorted(p for p in d.iterdir() if (p / "journal.json").is_file()) if d.is_dir() else []


def revert(probe: Probe, backend, log=lambda line: None) -> list[str]:
    """Return the system to plain Fedora: undo every transaction that is not
    already rolled back, newest first. Each undo keeps rollback's guards (it
    refuses if packages changed since), and an interrupted revert is simply
    run again: finished transactions are skipped, a half-undone one resumes."""
    done, ours = [], set()
    for t in reversed(list_transactions(probe)):
        status = json.loads((t / "journal.json").read_text(encoding="utf-8"))["status"]
        if status == "rolled-back":
            continue
        log(f"reverting {t.name}")
        before = probe.installed_packages()
        done += rollback(t, probe, backend, log, ignore=ours)
        # Undoing a newer transaction (a disabled feature reinstalled) changes
        # packages the older ones recorded: those changes are revert's own,
        # not the user's, so they do not block the older undo.
        ours |= before ^ probe.installed_packages()
    return done


def _recover_delta(step: dict, installed: set[str]) -> None:
    """The step crashed before recording what dnf changed: derive the delta
    from the installed set journaled before it ran. This holds whether dnf
    finished or died midway, because rpm commits package by package and a
    killed transaction leaves a prefix installed (dependencies first, possibly
    without the requested package). The crashed step is the last one, so only
    changes made by hand after the crash could be mixed in; rollback prints
    every name it derives."""
    before = set(step["before"])
    step["added"], step["removed"] = sorted(installed - before), sorted(before - installed)


UNCONFIRMED = "unconfirmed"  # marker in a transaction directory (apply --confirm)


def require_confirmation(tx: Path, minutes: int, live: bool) -> str:
    """Commit-confirm (after VyOS's `commit-confirm`): unless `ushaos confirm`
    runs within `minutes`, a transient systemd timer rolls the transaction
    back. Returns the command that undoes it, for the user to see."""
    deadline = datetime.now(timezone.utc).timestamp() + minutes * 60
    atomic_write(tx / UNCONFIRMED, f"{int(deadline)}\n".encode())
    cmd = ["systemd-run", f"--unit=ushaos-confirm-{tx.name}", f"--on-active={minutes}min",
           "/usr/bin/ushaos", "rollback", "--if-unconfirmed", tx.name, "--yes"]
    if live:
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode != 0:
            # No timer means no safety net: undo now rather than leave a change
            # the user was promised would be reverted.
            raise ApplyError(f"could not schedule the automatic rollback: {r.stderr.strip()}")
    return " ".join(cmd)


def confirm(tx: Path, live: bool) -> bool:
    """Keep the transaction: drop the marker and the pending timer."""
    marker = tx / UNCONFIRMED
    if not marker.exists():
        return False
    if live:
        subprocess.run(["systemctl", "stop", f"ushaos-confirm-{tx.name}.timer"], capture_output=True)
    marker.unlink()
    return True


def unconfirmed(tx: Path) -> bool:
    return (tx / UNCONFIRMED).exists()


def rollback(tx: Path, probe: Probe, backend, log=lambda line: None, ignore: set[str] = frozenset()) -> list[str]:
    journal = json.loads((tx / "journal.json").read_text(encoding="utf-8"))
    if journal["status"] == "rolled-back":
        raise ApplyError("transaction already rolled back")
    done = []
    installed = probe.installed_packages()
    pkg_steps = [s for s in journal["steps"] if s["op"] in ("install", "remove")]
    # An interrupted rollback has already changed packages itself, so it resumes
    # from its own journal instead of failing the "nothing changed since" check.
    resuming = journal["status"] == "rolling-back"
    if (not resuming and pkg_steps and "packages_after" in journal
            and (set(journal["packages_after"]) ^ installed) - set(ignore)):
        # Something else changed the package set since: undoing this
        # transaction could take the user's newer software with it.
        raise ApplyError("installed packages changed since this transaction; "
                         "refusing automatic package rollback")
    # Every undo step is idempotent, so a resumed rollback simply runs them all again.
    journal["status"] = "rolling-back"

    def save():
        atomic_write(tx / "journal.json", json.dumps(journal, indent=2).encode())

    save()
    for step in reversed(journal["steps"]):
        op = step["op"]
        if op in ("install", "remove") and "added" not in step and "before" in step:
            _recover_delta(step, installed)
            done.append(f"recovered from journal: dnf added {' '.join(step['added']) or '-'}"
                        f", removed {' '.join(step['removed']) or '-'}")
            log(done[-1])
        if op == "install":
            # Ask dnf to remove only what was requested: its resolver handles
            # dependencies, rich dependencies and protected packages correctly.
            # Flatpaks the step added (runtimes included) go in the same call, so
            # they leave before the flatpak RPM, which may be among the requested;
            # once it is gone they could neither be removed nor seen.
            flat = {p for p in step.get("added", []) if p.startswith("flatpak:")}
            if pkgs := sorted((set(step["packages"]) | flat) & installed):
                backend.remove(pkgs)
            installed = probe.installed_packages()
            # dnf5 does not clean weak dependencies on remove: take the rest of
            # the recorded delta explicitly. dnf still refuses anything that is
            # required or protected; that is reported, not fatal.
            if leftover := sorted(set(step.get("added", [])) & installed):
                try:
                    backend.remove(leftover)
                except ApplyError:
                    # dnf rejects the whole batch for one needed package;
                    # retry individually so the rest still goes.
                    for pkg in leftover:
                        try:
                            backend.remove([pkg])
                        except ApplyError:
                            pass
                installed = probe.installed_packages()
            kept = sorted(set(step.get("added", [])) & installed)
            if kept:  # still needed or protected according to dnf; never silent
                done.append(f"kept by dnf {' '.join(kept)}")
                log(done[-1])
        elif op == "remove":
            removed = step.get("removed", step["packages"])
            # Signing keys are not installable by name: dnf imports them again
            # from the restored repository file when its packages come back.
            if pkgs := sorted(p for p in set(removed) - installed if not p.startswith("gpg-pubkey-")):
                backend.install(pkgs)
            installed = probe.installed_packages()
        elif op in ("file", "kde", "delete"):
            target = probe.path(step["path"])
            if "link" in step:
                tmp = tmp_path(target)
                tmp.unlink(missing_ok=True)
                os.symlink(step["link"], tmp)
                replace(tmp, target)
            elif step["existed"]:
                atomic_write(target, (tx / "backup" / step["backup"]).read_bytes(), step["mode"])
            elif target.exists():
                target.unlink()
            # A crash inside atomic_write leaves its temporary file behind.
            tmp_path(target).unlink(missing_ok=True)
            for d in step.get("created_dirs", []):  # deepest first; keep any the user filled
                try:
                    probe.path(d).rmdir()
                except OSError:
                    break
        done.append(f"undo {op} {step.get('path') or ' '.join(step['packages'])}")
        log(done[-1])
    journal["status"] = "rolled-back"
    save()
    (tx / UNCONFIRMED).unlink(missing_ok=True)
    return done
