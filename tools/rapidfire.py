"""Deterministic Rapid Fire channel helper (no LLM involvement).

  python tools/rapidfire.py post <channel-dir> <kind> <slug> <file>
      Atomically writes <channel-dir>/<UTC>-ushaos-<id>-<slug>.<ext> with a
      unique id. Never overwrites an existing file.
  python tools/rapidfire.py since <channel-dir> <cursor-file>
      Lists files not seen before (sorted), then records them in the cursor.

The channel is shared by every participating agent: post only sanitized text.
"""

import os
import secrets
import sys
from datetime import datetime, timezone
from pathlib import Path


def post(channel: Path, kind: str, slug: str, src: Path) -> Path:
    utc = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H%MZ")
    uid = secrets.token_hex(3)
    dest = channel / kind / f"{utc}-ushaos-{uid}-{slug}{src.suffix}"
    dest.parent.mkdir(parents=True, exist_ok=True)
    body = src.read_text(encoding="utf-8").replace("{{ID}}", f"ushaos-{utc}-{uid}").replace("{{UTC}}", utc)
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
