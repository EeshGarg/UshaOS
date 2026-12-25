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


def classify(changes: list[Change], ours: set[str]) -> dict[str, list[Change]]:
    groups: dict[str, list[Change]] = {"unexpected": [], "ushaos": [], "config": [], "minor": []}
    for c in changes:
        if c.path in ours:
            groups["ushaos"].append(c)
        elif not c.substantive:
            groups["minor"].append(c)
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
                 f"{len(groups['ushaos'])} written by UshaOS, {len(groups['minor'])} with only timestamps changed")
    if bad:
        lines.append("to restore one: rpm -qf PATH, then dnf reinstall PACKAGE")
    return "\n".join(lines)
