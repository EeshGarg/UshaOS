"""Deterministic Rapid Fire channel helper (no LLM involvement).

  python tools/rapidfire.py post <channel-dir> <kind> <slug> <file>
      Atomically writes <channel-dir>/<kind>/<YYYY-MM-DDTHHMMSSZ>-ushaos-<id>-<slug>.<ext>
      with a unique id. Never overwrites an existing file. Refuses text with
      emails, IP addresses, hostnames, drive, UNC or user paths.
  python tools/rapidfire.py since <channel-dir> <cursor-file>
      Lists files not seen before (sorted), then records them in the cursor.

The channel is shared by every participating agent: post only sanitized text.
"""

import os
import re
import secrets
import sys
from datetime import datetime, timezone
from pathlib import Path


# MrManager's reader (lib/channel.mjs NAME_RE) accepts only
# YYYY-MM-DDTHHMMSSZ-<project>-<6 lowercase hex>-<topic>.<ext>.
NAME_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{6}Z-[a-z0-9-]+-[0-9a-f]{6}-[a-z0-9-]+\.[a-z]+$")
SLUG_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
# The channel is shared: refuse text that names people, machines or paths.
LEAKS = {
    "email address": re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+"),
    "IPv4 address": re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b"),
    "UNC path": re.compile(r"\\\\[\w.$-]+\\"),
    "drive path": re.compile(r"\b[A-Za-z]:[\\/]"),
    "user path": re.compile(r"(?i)(/home/|/Users/|\\Users\\|/c/Users)"),
    "hostname": re.compile(r"(?i)\b[\w-]+\.(?:local|lan|internal|corp|home\.arpa)\b"),
}


def leaks(text: str) -> list[str]:
    return [f"{kind}: {m.group(0)!r}" for kind, rx in LEAKS.items() for m in [rx.search(text)] if m]


def post(channel: Path, kind: str, slug: str, src: Path) -> Path:
    utc = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H%M%SZ")
    uid = secrets.token_hex(3)
    if not SLUG_RE.match(slug):
        raise SystemExit(f"slug {slug!r}: lowercase letters, digits and single hyphens only")
    dest = channel / kind / f"{utc}-ushaos-{uid}-{slug}{src.suffix}"
    if not NAME_RE.match(dest.name):
        raise SystemExit(f"{dest.name}: not a channel file name readers accept")
    body = src.read_text(encoding="utf-8").replace("{{ID}}", f"ushaos-{utc}-{uid}").replace("{{UTC}}", utc)
    if found := leaks(body):
        raise SystemExit("refusing to post, the text is not sanitized: " + "; ".join(found))
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_name(f".{dest.name}.tmp")
    tmp.write_text(body, encoding="utf-8", newline="\n")
    os.link(tmp, dest)  # fails if dest exists: never overwrite another report
    tmp.unlink()
    return dest


def since(channel: Path, cursor: Path) -> list[str]:
    """Cursor = the set of files already seen (path order spans directories,
    so a single high-water mark would miss new files in earlier folders)."""
    seen = set(cursor.read_text(encoding="utf-8").split("\n")) if cursor.is_file() else set()
    files = sorted(str(p.relative_to(channel)).replace("\\", "/")
                   for p in channel.rglob("*") if p.is_file() and not p.name.startswith("."))
    new = [f for f in files if f not in seen]
    tmp = cursor.with_name(cursor.name + ".tmp")
    tmp.write_text("\n".join(files), encoding="utf-8")
    os.replace(tmp, cursor)
    return new

if __name__ == "__main__":
    cmd, *a = sys.argv[1:]
    if cmd == "post":
        print(post(Path(a[0]), a[1], a[2], Path(a[3])))
    elif cmd == "since":
        print("\n".join(since(Path(a[0]), Path(a[1]))))
    else:
        sys.exit(__doc__)
