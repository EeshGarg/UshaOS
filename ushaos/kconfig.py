"""Minimal, line-preserving editor for KDE (KConfig) INI files.

Only sets a single ``key=value`` in a group and leaves every other line,
comment and ordering untouched, so repeated runs are byte-for-byte idempotent.
Nested groups are written "A/B" in manifests and ``[A][B]`` on disk.
"""

from __future__ import annotations


def _header(group: str) -> str:
    return "".join(f"[{part}]" for part in group.split("/"))


def validate(group: str, key: str, value: str) -> None:
    """Reject settings that could not be read back exactly, which would make
    the plan never converge, or that would corrupt the file's structure."""
    parts = group.split("/")
    if any(not g or g != g.strip() or any(c in g for c in "[]\n\r\0") for g in parts):
        raise ValueError(f"invalid KConfig group {group!r}")
    if (not key or key != key.strip() or key[0] in "#[" or "=" in key
            or any(c in key for c in "\n\r\0")):
        raise ValueError(f"invalid KConfig key {key!r}")
    if value != value.strip() or any(c in value for c in "\n\r\0"):
        raise ValueError(f"invalid KConfig value {value!r}: no surrounding whitespace or line breaks")


def get(text: str, group: str, key: str) -> str | None:
    header, current = _header(group), None
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("["):
            current = s
        elif current == header and "=" in s and not s.startswith("#"):
            k, v = s.split("=", 1)
            if k.strip() == key:
                return v.strip()  # KConfig ignores whitespace around values
    return None


def set_value(text: str, group: str, key: str, value: str) -> str:
    validate(group, key, value)
    header = _header(group)
    nl = "\r\n" if "\r\n" in text else "\n"  # keep the file's line endings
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
                return nl.join(lines) + nl
            if s:
                group_end = i + 1
    if found_group:
        lines.insert(group_end, f"{key}={value}")
    else:
        if lines and lines[-1].strip():
            lines.append("")
        lines += [header, f"{key}={value}"]
    return nl.join(lines) + nl
