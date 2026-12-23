"""Deterministic planning: desired profile + observed state -> ordered actions.

The same inputs always produce the same plan and plan id. An empty action list
means the system already matches the profile (idempotency).
"""

from __future__ import annotations

import hashlib
import json
import os
from dataclasses import dataclass, field

from . import kconfig
from .hardware import capabilities
from .manifest import Profile
from .probe import Probe

STATE_PATH = "/var/lib/ushaos/state.json"
XDG_DIR = "/etc/xdg"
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


def build(profile: Profile, probe: Probe) -> Plan:
    caps = capabilities(probe.hardware_raw())
    plan = Plan(profile.id, list(profile.layers), caps, compatibility(profile, probe))

    desired = set(profile.install)
    for c in profile.conditionals:
        if c.capability in caps:
            desired.update(c.install)
    desired -= profile.remove
    plan.managed = sorted(desired)

    installed = probe.installed_packages()
    to_install = sorted(desired - installed)
    to_remove = sorted(profile.remove & installed)
    if to_remove:
        plan.actions.append({"op": "remove", "packages": to_remove})
    if to_install:
        plan.actions.append({"op": "install", "packages": to_install})

    for path in sorted(profile.files):
        spec = profile.files[path]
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

    # Upgrade handling: packages a previous run managed that the profile no
    # longer wants are reported, never silently removed.
    prev = probe.read_file(STATE_PATH)
    if prev:
        managed = set(json.loads(prev).get("managed_packages", []))
        plan.released = sorted((managed - desired) & installed)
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
            lines.append(f"{a['op']:8} {' '.join(a['packages'])}")
        elif a["op"] == "file":
            lines.append(f"file     {a['path']} ({'update' if a['exists'] else 'create'}, mode {a['mode']})")
        elif a["op"] == "kde":
            lines.append(f"kde      {a['path']} [{a['group']}] {a['key']}: {a['from']!r} -> {a['value']!r}")
    for p in plan.released:
        lines.append(f"note     {p} is no longer managed by the profile (left installed)")
    return "\n".join(lines)
