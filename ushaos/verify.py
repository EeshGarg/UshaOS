"""System integrity: what changed since the packages were installed.

Windows has `sfc /scannow`, macOS has the sealed system volume; on Fedora the
answer already exists in `rpm -Va`, but its output is a wall of flags that
mixes expected edits (configuration, files UshaOS itself wrote) with real
damage. This module reads that output and sorts it. Read-only: it never
repairs (`dnf reinstall PACKAGE` does, and stays the user's decision).
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

# rpm -V flag positions: S size, M mode, 5 digest, D device, L link, U user,
# G group, T mtime, P capabilities. '.' passed, '?' could not be tested.
CONTENT_FLAGS = set("SM5DLUGP")
PERMISSION_FLAGS = set("MUG")  # mode, user, group
# Filesystems that store no Unix permissions: a mode or owner "change" there
# is the mount's fixed mapping (an EFI system partition is FAT), not damage.
NO_PERMISSION_FS = {"vfat", "msdos", "exfat", "iso9660", "udf"}
# Recreated at every boot by systemd/tmpfiles: not what the package installed.
RUNTIME_PREFIXES = ("/run/", "/var/run/", "/dev/", "/tmp/", "/proc/", "/sys/")
EXPECTED_ATTRS = {"c", "g"}  # configuration and ghost files change by design


@dataclass(frozen=True)
class Change:
    flags: str  # nine flag characters, or "missing"
    attr: str   # rpm file attribute: c d g l r, or ""
    path: str

    @property
    def substantive(self) -> bool:
        """Content, ownership or permissions changed, or the file is gone.
        mtime alone is not damage; '?' (untestable, e.g. unreadable) is not
        evidence either way."""
        return self.flags == "missing" or bool(CONTENT_FLAGS & set(self.flags))


def _attr_path(rest: str) -> tuple[str, str] | None:
    """'c /etc/x' or '/usr/bin/x' (attribute column blank) -> (attr, path)."""
    rest = rest.strip()
    if rest.startswith("/"):
        return "", rest
    attr, sep, path = rest.partition(" ")
    if sep and len(attr) == 1 and path.lstrip().startswith("/"):
        return attr, path.lstrip()
    return None


def parse(text: str) -> list[Change]:
    out = []
    for line in text.splitlines():
        if line.startswith("missing "):
            flags, rest = "missing", line[len("missing"):]
        else:
            flags, sep, rest = line.partition(" ")
            if not sep or len(flags) != 9 or not set(flags) <= set("SM5DLUGTP.?"):
                continue  # rpm's own diagnostics, e.g. "Unsatisfied dependencies for ..."
        found = _attr_path(rest)
        if found:
            out.append(Change(flags, *found))
    return out


def ushaos_paths(tx_dir: Path) -> set[str]:
    """Files UshaOS has written, from every journal: changes to them are ours."""
    paths: set[str] = set()
    if not tx_dir.is_dir():
        return paths
    for j in sorted(tx_dir.glob("*/journal.json")):
        try:
            steps = json.loads(j.read_text(encoding="utf-8")).get("steps", [])
        except (OSError, ValueError):
            continue
        paths.update(s["path"] for s in steps if isinstance(s, dict) and s.get("op") in ("file", "kde")
                     and isinstance(s.get("path"), str))
    return paths


def parse_mountinfo(text: str) -> list[tuple[str, str]]:
    """(mount point, filesystem type) from /proc/self/mountinfo, longest first."""
    mounts = []
    for line in text.splitlines():
        left, sep, right = line.partition(" - ")
        f, r = left.split(), right.split()
        if sep and len(f) >= 5 and r:
            mounts.append((f[4].replace("\\040", " "), r[0]))
    return sorted(mounts, key=lambda m: len(m[0]), reverse=True)


def fs_type(path: str, mounts: list[tuple[str, str]]) -> str | None:
    for point, fstype in mounts:
        if path == point or path.startswith(point.rstrip("/") + "/"):
            return fstype
    return None


def classify(changes: list[Change], ours: set[str],
             mounts: list[tuple[str, str]] | None = None) -> dict[str, list[Change]]:
    groups: dict[str, list[Change]] = {"unexpected": [], "ushaos": [], "config": [], "minor": [],
                                       "runtime": [], "no-permissions": []}
    for c in changes:
        perm_only = c.flags != "missing" and (CONTENT_FLAGS & set(c.flags)) <= PERMISSION_FLAGS
        if c.path in ours:
            groups["ushaos"].append(c)
        elif not c.substantive:
            groups["minor"].append(c)
        elif (c.path + "/").startswith(RUNTIME_PREFIXES):
            groups["runtime"].append(c)
        elif perm_only and mounts and fs_type(c.path, mounts) in NO_PERMISSION_FS:
            groups["no-permissions"].append(c)
        elif c.attr in EXPECTED_ATTRS:
            groups["config"].append(c)
        else:
            groups["unexpected"].append(c)
    return groups


def report(groups: dict[str, list[Change]]) -> str:
    bad = groups["unexpected"]
    lines = [f"{len(bad)} unexpected change{'s' if len(bad) != 1 else ''} to packaged files"
             if bad else "no unexpected changes to packaged files"]
    lines += [f"unexpected: {c.flags} {c.path}" for c in bad]
    lines.append(f"{len(groups['config'])} configuration files edited, "
                 f"{len(groups['ushaos'])} written by UshaOS, {len(groups['minor'])} with only timestamps changed, "
                 f"{len(groups['runtime'])} runtime (recreated at boot), "
                 f"{len(groups['no-permissions'])} permissions on filesystems without them")
    if bad:
        lines.append("to restore one: rpm -qf PATH, then dnf reinstall PACKAGE")
    return "\n".join(lines)
