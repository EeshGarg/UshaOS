"""Minimal, line-preserving editor for KDE (KConfig) INI files.

Only sets a single ``key=value`` in a group and leaves every other line,
comment and ordering untouched, so repeated runs are byte-for-byte idempotent.
Nested groups are written "A/B" in manifests and ``[A][B]`` on disk.
"""

from __future__ import annotations


def _header(group: str) -> str:
    return "".join(f"[{part}]" for part in group.split("/"))


def get(text: str, group: str, key: str) -> str | None:
    header, current = _header(group), None
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("["):
            current = s
        elif current == header and "=" in s and not s.startswith("#"):
            k, v = s.split("=", 1)
            if k.strip() == key:
                return v
    return None


def set_value(text: str, group: str, key: str, value: str) -> str:
    if "\n" in value or "\n" in key:
        raise ValueError("KConfig keys and values must be single-line")
    header = _header(group)
    lines = text.splitlines()
    current, group_end, found_group = None, None, False
    for i, line in enumerate(lines):
        s = line.strip()
        if s.startswith("["):
            if current == header:
                break
            current = s
            if s == header:
                found_group, group_end = True, i + 1
            continue
        if current == header:
            if "=" in s and not s.startswith("#") and s.split("=", 1)[0].strip() == key:
                lines[i] = f"{key}={value}"
                return "\n".join(lines) + "\n"
            if s:
                group_end = i + 1
    if found_group:
        lines.insert(group_end, f"{key}={value}")
    else:
        if lines and lines[-1].strip():
            lines.append("")
        lines += [header, f"{key}={value}"]
    return "\n".join(lines) + "\n"
