"""`ushaos storage`: estimate, compress and verify one file through a
compression provider (ADR 0015, docs/STORAGE.md section 3).

UshaOS owns the request, the checks and the wording; the provider owns the
compression. No provider ships yet, so without one every operation says so
and changes nothing. The original is never touched by UshaOS, and a
provider's result is only accepted if it keeps the contract.
"""
from __future__ import annotations

import json
import subprocess
import uuid
from pathlib import Path

PROVIDER_DIR = Path("/usr/share/ushaos/storage-providers")
OPERATIONS = ("estimate", "compress", "verify")
NO_PROVIDER = ("No compression provider is installed. UshaOS cannot estimate, compress or verify "
               "files yet. Nothing was changed.")


class StorageError(RuntimeError):
    def __init__(self, message: str, code: int = 1):
        super().__init__(message)
        self.code = code


def providers(directory: Path = PROVIDER_DIR) -> list[dict]:
    """Valid registrations, by file name; a malformed one is skipped, never run."""
    found = []
    for f in sorted(directory.glob("*.json")) if directory.is_dir() else []:
        try:
            reg = json.loads(f.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        cmd = reg.get("command")
        if (reg.get("schema") == 1 and isinstance(reg.get("id"), str) and isinstance(cmd, list)
                and cmd and all(isinstance(c, str) and c for c in cmd)
                and isinstance(reg.get("operations"), list)):
            found.append(reg)
    return found


def output_path(src: Path) -> Path:
    """Where a compressed copy goes: next to the original, never over a file."""
    out = src.with_name(f"{src.stem}.compressed{src.suffix}")
    n = 2
    while out.exists():
        out = src.with_name(f"{src.stem}.compressed-{n}{src.suffix}")
        n += 1
    return out


def run(operation: str, path: Path, directory: Path = PROVIDER_DIR, timeout: float = 24 * 3600,
        progress=lambda done, total: None) -> dict:
    out: list[Path] = []  # the output path, once chosen: it did not exist before this run
    try:
        return _run(operation, path, directory, timeout, progress, out)
    except StorageError:
        # An unverified or partial copy is not offered as usable, so it does not stay.
        if out and out[0].is_file():
            out[0].unlink()
        raise


def _run(operation, path, directory, timeout, progress, chosen) -> dict:
    if operation not in OPERATIONS:
        raise StorageError(f"unknown operation {operation!r}", 2)
    src = Path(path).resolve()
    if not src.is_file():
        raise StorageError(f"{path}: not a regular file", 2)
    usable = [p for p in providers(directory) if operation in p["operations"]]
    if not usable:
        raise StorageError(NO_PROVIDER, 3)
    prov = usable[0]
    out = output_path(src) if operation == "compress" else None
    if out:
        chosen.append(out)
    req = {"schema": 1, "request_id": str(uuid.uuid4()), "operation": operation, "input": str(src),
           "output": str(out) if out else None, "lossless": True, "dry_run": operation == "estimate"}
    before = src.stat()
    try:
        r = subprocess.run(prov["command"], input=json.dumps(req), capture_output=True, text=True,
                           timeout=timeout, check=False)
    except (OSError, subprocess.TimeoutExpired) as e:
        raise StorageError(f"the provider {prov['id']} could not run: {e}") from None
    final = None
    for line in r.stdout.splitlines():
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        if not isinstance(ev, dict) or ev.get("request_id") != req["request_id"]:
            continue  # stray output, or another request's
        if ev.get("event") == "progress":
            progress(ev.get("done_bytes", 0), ev.get("total_bytes", 0))
        elif ev.get("event") in ("result", "error"):
            final = ev
    now = src.stat()
    if (now.st_size, now.st_mtime_ns) != (before.st_size, before.st_mtime_ns):
        raise StorageError(f"the provider {prov['id']} changed the original file; do not trust its output")
    if final is None or r.returncode not in (0, 1, 2, 3, 130):
        raise StorageError(f"the provider {prov['id']} gave no result (exit {r.returncode})")
    if final["event"] == "error":
        raise StorageError(final.get("message") or final.get("code") or "the provider failed",
                           3 if r.returncode == 3 else 1)
    if r.returncode != 0:
        raise StorageError(f"the provider {prov['id']} reported a result but exited {r.returncode}")
    if operation == "compress" and final.get("status") == "ok":
        if not (final.get("verified") is True and out.is_file()):
            raise StorageError("the compressed copy was not verified, so it is not offered as usable")
        final["output"] = str(out)
    final["provider"] = prov["id"]
    return final


def describe(operation: str, result: dict) -> str:
    """One plain sentence for a person."""
    status = result.get("status")
    a, b = result.get("input_bytes") or 0, result.get("output_bytes") or 0
    saved = f"{(a - b) / a:.0%}" if a else "?"
    if status == "no_gain":
        return "This file would not get smaller. Nothing was changed."
    if status == "unsupported":
        return "This kind of file is not supported yet. Nothing was changed."
    if operation == "estimate":
        return f"Estimated: {_size(a)} could become about {_size(b)} (saves {saved}). Nothing was changed."
    if operation == "compress":
        return (f"Compressed copy saved as {Path(result['output']).name}: {_size(b)} instead of {_size(a)} "
                f"(saves {saved}). It was verified. The original is unchanged.")
    return "The compressed copy verified correctly." if result.get("verified") else \
        "The compressed copy did NOT verify. Keep the original."


def _size(n: int) -> str:
    for unit in ("bytes", "KB", "MB", "GB", "TB"):
        if n < 1000 or unit == "TB":
            return f"{n:.0f} {unit}" if unit == "bytes" else f"{n:.1f} {unit}"
        n /= 1000
    return str(n)
