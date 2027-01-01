"""Deterministic planning: desired profile + observed state -> ordered actions.

The same inputs always produce the same plan and plan id. An empty action list
means the system already matches the profile (idempotency).
"""

from __future__ import annotations

import hashlib
import json
import os
import re
from dataclasses import dataclass, field

from . import kconfig
from .hardware import capabilities
from .manifest import Profile
from .probe import Probe, parse_os_release

STATE_PATH = "/var/lib/ushaos/state.json"
TX_DIR = "/var/lib/ushaos/transactions"
XDG_DIR = "/etc/xdg"
# Chameleon (ADR 0020): the login screen's machine-wide default session, read by
# Plasma Login Manager's greeter from [Greeter] PreselectedSession.
LOGIN_CONF = "/etc/plasmalogin.conf"
DESKTOPS = {  # name: (feature that installs it, session file); KDE is the base
    "kde": (None, "plasma.desktop"),
    "gnome": ("desktop-gnome", "gnome.desktop"),
    "sway": ("desktop-sway", "sway.desktop"),
}
POSIX = os.name == "posix"  # file modes are only meaningful on the Linux target


@dataclass
class Plan:
    profile: str
    layers: list[str]
    capabilities: list[str]
    errors: list[str] = field(default_factory=list)
    actions: list[dict] = field(default_factory=list)
    released: list[str] = field(default_factory=list)
    managed: list[str] = field(default_factory=list)  # desired packages; not part of the plan id
    features: list[str] = field(default_factory=list)
    disabled: list[str] = field(default_factory=list)  # profile defaults the user turned off

    @property
    def id(self) -> str:
        body = json.dumps({"profile": self.profile, "actions": self.actions}, sort_keys=True)
        return hashlib.sha256(body.encode()).hexdigest()[:16]

    def to_dict(self) -> dict:
        return {
            "plan_id": self.id,
            "profile": self.profile,
            "layers": self.layers,
            "capabilities": self.capabilities,
            "errors": self.errors,
            "actions": self.actions,
            "released_packages": self.released,
            "features": self.features,
        }


def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def compatibility(profile: Profile, probe: Probe) -> list[str]:
    osr = probe.os_release()
    errors = []
    if osr.get("ID") != profile.target_os:
        errors.append(f"unsupported OS {osr.get('ID')!r}; profile targets {profile.target_os!r}")
    if profile.target_variants and osr.get("VARIANT_ID") not in profile.target_variants:
        errors.append(f"unsupported variant {osr.get('VARIANT_ID')!r}; expected one of {list(profile.target_variants)}")
    try:
        version = int(osr.get("VERSION_ID", "0"))
    except ValueError:
        version = 0  # e.g. rawhide reports a non-numeric id
    if version < profile.min_version:
        errors.append(f"version {osr.get('VERSION_ID')!r} is older than the minimum {profile.min_version}")
    if probe.is_ostree():
        errors.append("image-based (ostree) system detected; UshaOS transforms traditional mutable installs only")
    return errors


# Text identity (ADR 0012): /etc/os-release overrides /usr/lib/os-release, which
# Fedora's release package owns and keeps current. Fedora ships /etc/os-release
# as a symbolic link to it; UshaOS replaces the link with a rebranded copy, and
# rollback restores the link itself.
OS_RELEASE, OS_RELEASE_BASE = "/etc/os-release", "/usr/lib/os-release"


def _quote(value: str) -> str:
    return '"' + "".join("\\" + c if c in '\\"$`' else c for c in value) + '"'


def rebrand(base: str, name: str) -> str:
    """Fedora's os-release naming UshaOS: NAME, PRETTY_NAME (what the installer
    title and boot entries show) and DEFAULT_HOSTNAME. ID, VERSION_ID and
    VARIANT_ID stay Fedora's, so tools, upgrades and this planner still
    recognise the system. LOGO goes: the branding is text only."""
    fields = parse_os_release(base)
    version = fields.get("VERSION") or fields.get("VERSION_ID")
    pretty = f"{name} {version}" if version else name
    host = re.sub(r"[^a-z0-9-]", "", name.lower()) or "localhost"
    out = [f"# {name} identity over {OS_RELEASE_BASE}, written by ushaos; `ushaos revert` restores Fedora's."]
    seen = set()
    for line in base.splitlines():
        key = line.split("=", 1)[0].strip()
        if key == "NAME":
            out.append(f"NAME={_quote(name)}")
        elif key == "PRETTY_NAME":
            out.append(f"PRETTY_NAME={_quote(pretty)}")
        elif key == "DEFAULT_HOSTNAME":
            out.append(f"DEFAULT_HOSTNAME={_quote(host)}")
        elif key != "LOGO":
            out.append(line)
        seen.add(key)
    if "PRETTY_NAME" not in seen:
        out.append(f"PRETTY_NAME={_quote(pretty)}")
    if "DEFAULT_HOSTNAME" not in seen:
        out.append(f"DEFAULT_HOSTNAME={_quote(host)}")
    return "\n".join(out) + "\n"


# Opt-in features and the system capabilities they cannot work without.
REPO_DIRS = ("/etc/yum.repos.d/", "/etc/pki/rpm-gpg/", "/etc/flatpak/remotes.d/")
FLATPAK = "flatpak:"  # package-set prefix for system Flatpak apps and runtimes
FEATURE_REQUIRES = {"lexe": ["kernel.userns"]}  # .LEXE never launches unconfined


def _previous_state(probe: Probe) -> dict:
    raw = probe.read_file(STATE_PATH)
    return json.loads(raw) if raw else {}


def _unmanageable(probe: Probe, path: str) -> str | None:
    target = probe.path(path)
    if target.is_symlink():
        return "is a symbolic link; UshaOS only manages regular files"
    if target.exists() and not target.is_file():
        return "exists and is not a regular file"
    for parent in target.parents:
        if parent == probe.root:
            break
        if parent.exists() and not parent.is_dir():
            return f"parent {parent.relative_to(probe.root).as_posix()} is not a directory"
    return None


def _ushaos_history(probe: Probe) -> tuple[set[str], list[tuple[list, list]], dict[str, dict]]:
    """What UshaOS itself did, replayed in order from the journals of the
    transactions still in effect: the packages it added and has not removed
    since, each install's request with its real delta, and the first write of
    each path since UshaOS last deleted it (that step's backup holds the file
    as it was before UshaOS). A package or file the user brings back after
    UshaOS removed it is the user's again."""
    owned, installs, first = set(), [], {}
    d = probe.path(TX_DIR)
    for t in sorted(d.iterdir()) if d.is_dir() else []:
        try:
            j = json.loads((t / "journal.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if j.get("status") in ("rolled-back", "rolling-back"):
            continue
        for s in j.get("steps", []):
            op = s.get("op")
            if op in ("install", "remove"):
                if op == "install":
                    owned.update(s.get("added", []))
                    installs.append((s.get("packages", []), s.get("added", [])))
                owned.difference_update(s.get("removed", []))
            elif op == "delete":
                first.pop(s.get("path"), None)
            elif op == "file" and s.get("path") not in first:
                first[s["path"]] = {**s, "tx": t}
    return owned, installs, first


def _drop_feature_files(probe: Probe, paths: set[str], first: dict[str, dict], plan: Plan) -> None:
    """A disabled feature's files go back to how they were before UshaOS first
    wrote them: deleted if it created them, else the original bytes restored."""
    for path in sorted(paths):
        step = first.get(path)
        if step is None or probe.read_file(path) is None:
            continue  # not UshaOS's, or already gone
        if not step.get("existed"):
            plan.actions.append({"op": "delete", "path": path})
            continue
        if "backup" not in step:
            plan.errors.append(f"{path}: replaced a link before UshaOS wrote it; use `ushaos switch` to restore it")
            continue
        raw = (step["tx"] / "backup" / step["backup"]).read_bytes()
        try:
            content = raw.decode("utf-8")
        except UnicodeDecodeError:
            plan.errors.append(f"{path}: its original is not text; use `ushaos switch` to restore it")
            continue
        plan.actions.append({"op": "file", "path": path, "mode": f"{step['mode']:04o}", "sha256": _sha(raw),
                             "exists": True, "content": content})


def build(profile: Profile, probe: Probe, enable: set[str] = frozenset(),
          disable: set[str] = frozenset(), hardware: bool = True, session: str | None = None) -> Plan:
    # hardware=False plans for no particular machine: an image build must not
    # bake in the build host's capabilities. Hardware-conditional packages are
    # then left to the first plan on the real machine.
    hw = capabilities(probe.hardware_raw()) if hardware else []
    prev = _previous_state(probe)
    # Features persist across runs once enabled, until explicitly disabled.
    # A profile default the user turned off stays off (Server's `vm`, unticked).
    disabled = (set(prev.get("disabled_features", [])) | set(disable)) - set(enable)
    known = set(FEATURE_REQUIRES) | {c.capability[len("feature."):] for c in profile.conditionals
                                     if c.capability.startswith("feature.")}
    # A remembered feature this profile does not offer stays behind: `switch`
    # from Desktop (Brave and the Flathub apps on by default, ADR 0019) to Base
    # must not fail on them. Asked-for and default features are still checked.
    remembered = set(prev.get("features", [])) & known
    features = ((set(profile.features) - disabled) | remembered | set(enable)) - set(disable)
    caps = sorted(set(hw) | {f"feature.{f}" for f in features})
    plan = Plan(profile.id, list(profile.layers), caps, compatibility(profile, probe))
    plan.features = sorted(features)
    plan.disabled = sorted(disabled & set(profile.features))
    # A misspelt feature would otherwise be remembered and silently do nothing.
    for f in sorted((set(profile.features) | set(enable)) - known):
        plan.errors.append(f"unknown feature {f!r}; this profile offers: {', '.join(sorted(known)) or 'none'}")
    for f in sorted(features):
        missing = [c for c in FEATURE_REQUIRES.get(f, []) if hardware and c not in hw]
        if missing:
            plan.errors.append(f"feature {f!r} needs {', '.join(missing)}, which this system lacks")

    desired = set(profile.install)
    files = dict(profile.files)
    for c in profile.conditionals:
        if c.capability in caps:
            desired.update(c.install)
            desired.update(f"{FLATPAK}{app}" for app in c.flatpak)
            for spec in c.files:
                if files.get(spec.path, spec) != spec:
                    plan.errors.append(f"{spec.path}: declared twice with different content")
                files[spec.path] = spec
    desired -= profile.remove
    plan.managed = sorted(desired)
    # Features enabled before and disabled now (first human boot, backlog 49:
    # unticking one app ran a full revert). What the feature brought goes, and
    # only that: packages UshaOS itself added that nothing still wanted needs,
    # and files it wrote that no remaining layer declares.
    dropped = set(prev.get("features", [])) - features
    drop_pkgs, drop_files = set(), set()
    for c in profile.conditionals:
        if c.capability.startswith("feature.") and c.capability[len("feature."):] in dropped:
            drop_pkgs.update(c.install)
            drop_pkgs.update(f"{FLATPAK}{app}" for app in c.flatpak)
            drop_files.update(s.path for s in c.files)

    # Only regular files are managed: replacing a symlink or a directory would
    # not be restored exactly by rollback, so such targets are refused up front.
    for path in sorted(set(files) | {f"{XDG_DIR}/{f}" for (f, _, _) in profile.kde}):
        if problem := _unmanageable(probe, path):
            plan.errors.append(f"{path}: {problem}")

    installed = probe.installed_packages()
    to_install = sorted(desired - installed)
    to_remove = sorted(profile.remove & installed)
    if to_remove:
        plan.actions.append({"op": "remove", "packages": to_remove})
    owned, installs, first_write = _ushaos_history(probe) if dropped else (set(), [], {})
    # The dependencies and signing keys an install pulled in go too, but only
    # from an install that asked for nothing but this feature's packages: one
    # shared with the rest of the profile pulled in the whole desktop's
    # dependencies (real dnf, vmsmoke 2026-12-29: unticking VSCodium took udisks2,
    # btrfs-progs and ~190 more). Flatpak runtimes stay (other apps may use them).
    feature_only = set(drop_pkgs)
    for requested, added in installs:
        if requested and set(requested) <= feature_only:
            drop_pkgs.update(p for p in added if not p.startswith(FLATPAK))
    leaving = sorted((drop_pkgs - desired) & installed & owned)
    if leaving:
        # dnf would also remove whatever depends on them; apply removes only
        # the ones nothing else needs and keeps (and reports) the rest.
        plan.actions.append({"op": "remove", "packages": leaving, "unneeded_only": True})
    if to_install:
        plan.actions.append({"op": "install", "packages": to_install})

    for path in sorted(files):
        spec = files[path]
        new = spec.content.encode()
        current = probe.read_file(path)
        mode_differs = (
            POSIX and current is not None and (probe.path(path).stat().st_mode & 0o777) != spec.mode
        )
        if current != new or mode_differs:
            plan.actions.append({
                "op": "file", "path": path, "mode": f"{spec.mode:04o}", "sha256": _sha(new),
                "exists": current is not None, "content": spec.content,
            })

    _drop_feature_files(probe, drop_files - set(files), first_write, plan)

    if profile.identity:
        base = probe.read_file(OS_RELEASE_BASE)
        if OS_RELEASE in files:
            plan.errors.append(f"{OS_RELEASE}: written by the identity; declare it in [identity], not [[files]]")
        elif base is not None:  # every Fedora has it; a bare test root may not
            new = rebrand(base.decode("utf-8", "replace"), profile.identity).encode()
            target = probe.path(OS_RELEASE)
            if probe.read_file(OS_RELEASE) != new or (POSIX and not target.is_symlink() and target.exists()
                                                      and (target.stat().st_mode & 0o777) != 0o644):
                plan.actions.append({
                    "op": "file", "path": OS_RELEASE, "mode": "0644", "sha256": _sha(new),
                    "exists": target.exists() or target.is_symlink(), "content": new.decode(),
                })

    # Repository definitions and their signing keys must exist before dnf runs;
    # every other file is written after the packages (it may configure them).
    early = [a for a in plan.actions if a["op"] == "file" and a["path"].startswith(REPO_DIRS)]
    if early:
        plan.actions = early + [a for a in plan.actions if a not in early]

    for key in sorted(profile.kde):
        s = profile.kde[key]
        path = f"{XDG_DIR}/{s.file}"
        raw = probe.read_file(path)
        text = raw.decode("utf-8") if raw is not None else ""
        current = kconfig.get(text, s.group, s.key)
        if current != s.value:
            plan.actions.append({
                "op": "kde", "path": path, "group": s.group, "key": s.key,
                "value": s.value, "from": current,
            })

    # `ushaos desktop NAME` (ADR 0020): one journaled key, so rollback and
    # revert put the previous default session back. Not remembered: a later
    # plain plan leaves the login screen's choice alone.
    if session:
        if problem := _unmanageable(probe, LOGIN_CONF):
            plan.errors.append(f"{LOGIN_CONF}: {problem}")
        else:
            raw = probe.read_file(LOGIN_CONF)
            current = kconfig.get(raw.decode("utf-8") if raw is not None else "", "Greeter", "PreselectedSession")
            if current != session:
                plan.actions.append({"op": "kde", "path": LOGIN_CONF, "group": "Greeter",
                                     "key": "PreselectedSession", "value": session, "from": current})

    # Upgrade handling: packages a previous run managed that the profile no
    # longer wants are reported, never silently removed.
    if prev:
        managed = set(prev.get("managed_packages", []))
        plan.released = sorted((managed - desired) & installed - set(leaving))
    # A feature change with no package/file effect must still be recorded.
    if prev and (sorted(prev.get("features", [])) != plan.features
                 or sorted(prev.get("disabled_features", [])) != plan.disabled) and not plan.actions:
        plan.actions.append({"op": "state"})
    return plan


def summary(plan: Plan) -> str:
    lines = [f"plan {plan.id}  profile={plan.profile}  layers={'+'.join(plan.layers)}",
             f"capabilities: {', '.join(plan.capabilities) or '(none)'}"]
    for e in plan.errors:
        lines.append(f"ERROR: {e}")
    if not plan.actions:
        lines.append("no changes: system already matches the profile")
    for a in plan.actions:
        if a["op"] in ("install", "remove"):
            lines.append(f"{a['op']:8} {' '.join(a['packages'])}"
                         + (" (only if nothing else needs it)" if a.get("unneeded_only") else ""))
        elif a["op"] == "file":
            lines.append(f"file     {a['path']} ({'update' if a['exists'] else 'create'}, mode {a['mode']})")
        elif a["op"] == "delete":
            lines.append(f"delete   {a['path']} (UshaOS created it)")
        elif a["op"] == "state":
            lines.append(f"state    record features: {', '.join(plan.features) or '(none)'}")
        elif a["op"] == "kde":
            lines.append(f"kde      {a['path']} [{a['group']}] {a['key']}: {a['from']!r} -> {a['value']!r}")
    for p in plan.released:
        lines.append(f"note     {p} is no longer managed by the profile (left installed)")
    return "\n".join(lines)
