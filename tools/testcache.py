#!/usr/bin/env python3
"""Test-result cache: run a test module only when its inputs changed.

Owner directive 2026-12-27: compute is scarce, so a test that passed is not
run again until something it depends on changes. Disk is cheap; CPU and RAM
are not. Bytecode stays on disk (no -B), and pass records stay in
.testcache/ (gitignored).

Input-hash recipe for a module (record format rapidfire.testcache/1, shared
with the other repos):
  * the test file itself;
  * every repo-local Python module it imports, transitively (found with ast);
  * the data roots the suite reads: manifests/, image/, tools/, tests/fixtures/;
  * repo paths named by string literals in those files (a literal whose
    full path is missing pulls in its whole top-level entry);
  * config files (pyproject.toml, setup.cfg, tox.ini) and environment
    variables the suite reads (USHAOS_*, SOURCE_DATE_EPOCH, PYTHON*);
  * the interpreter (implementation and full version);
  * a lockfile, if the repo has one (UshaOS has none: stdlib only).
A module listed in WIDE hashes every tracked file instead. If any input
cannot be read or parsed, there is no hash and the module runs (fail closed).

A cached pass expires after --max-age-h hours (default 24, at most 168);
an unparsable or future timestamp is never reused.

A cached pass is only a skip on this machine. It never counts as release
verification: the full suite still runs on the workers before a release.
Nothing here deletes, skips in source or weakens a test.

  python tools/testcache.py run [tests.test_core ...] [--force]
        [--defer MODULE=REASON ...] [--min-free-gib 1.5]
  python tools/testcache.py status
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
import os
import platform
import subprocess
import sys
import time
from pathlib import Path

SCHEMA = "rapidfire.testcache/1"
REPO = Path(__file__).resolve().parent.parent
CACHE = REPO / ".testcache"
DATA_ROOTS = ("manifests", "image", "tools", "tests/fixtures")
LOCKFILES = ("package-lock.json", "requirements.lock", "poetry.lock")
WIDE = {"tests.test_hygiene"}  # reads every tracked file
CONFIGS = ("pyproject.toml", "setup.cfg", "tox.ini")
ENV_PREFIXES = ("USHAOS_", "SOURCE_DATE_EPOCH", "PYTHON")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def interpreter() -> str:
    return f"{platform.python_implementation().lower()}-{platform.python_version()}"


def tracked_files() -> list[Path]:
    try:
        out = subprocess.run(["git", "ls-files", "-z"], cwd=REPO,
                             capture_output=True, check=True).stdout
        files = [REPO / f for f in out.decode().split("\0") if f]
    except (OSError, subprocess.CalledProcessError):
        files = [p for p in REPO.rglob("*") if p.is_file()
                 and not {".git", "__pycache__", ".testcache"} & set(p.parts)]
    return [f for f in files if f.is_file()]


def module_path(name: str) -> Path | None:
    base = REPO.joinpath(*name.split("."))
    for cand in (base.with_suffix(".py"), base / "__init__.py"):
        if cand.is_file():
            return cand
    return None


def local_imports(path: Path) -> set[str]:
    """Repo-local modules imported by one file (absolute and relative)."""
    tree = ast.parse(path.read_bytes(), str(path))
    rel = path.relative_to(REPO).with_suffix("")
    pkg = list(rel.parts[:-1])
    names: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names.update(a.name for a in node.names)
        elif isinstance(node, ast.ImportFrom):
            if node.level:
                base = pkg[: len(pkg) - node.level + 1] if node.level > 1 else pkg
                mod = ".".join(base + ([node.module] if node.module else []))
            else:
                mod = node.module or ""
            names.add(mod)
            names.update(f"{mod}.{a.name}" for a in node.names)
    out = set()
    for n in names:
        parts = n.split(".")
        for i in range(1, len(parts) + 1):  # parent packages run too
            if module_path(".".join(parts[:i])):
                out.add(".".join(parts[:i]))
    return out


def inputs(test_id: str) -> list[Path]:
    if test_id in WIDE:
        return sorted(tracked_files())
    start = module_path(test_id)
    if start is None:
        raise SystemExit(f"no such test module: {test_id}")
    seen, todo = {start}, [start]
    while todo:
        for name in local_imports(todo.pop()):
            p = module_path(name)
            if p and p not in seen:
                seen.add(p)
                todo.append(p)
    roots = list(DATA_ROOTS) + [s for f in list(seen) for s in literal_paths(f)]
    for root in roots:
        d = REPO / root
        if d.is_file():
            seen.add(d)
        elif d.is_dir():
            seen.update(p for p in d.rglob("*") if p.is_file()
                        and "__pycache__" not in p.parts)
    seen.update(REPO / n for n in CONFIGS if (REPO / n).is_file())
    return sorted(seen)


def literal_paths(path: Path) -> set[str]:
    """Repo paths named by string literals in a file, e.g. "docs/x.json".

    Fail closed: a literal whose first component is a top-level repo entry
    pulls in that whole entry when the full path does not exist as written.
    """
    tops = {p.name for p in REPO.iterdir()} - {".git", ".testcache"}
    out = set()
    for node in ast.walk(ast.parse(path.read_bytes(), str(path))):
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            v = node.value.strip("/")
            first = v.split("/")[0]
            if "/" in v and first in tops:
                out.add(v if (REPO / v).exists() else first)
    return out


def recipe(test_id: str) -> dict | None:
    """The inputs of one module, or None when any cannot be determined.

    None never matches a record, so the module runs (fail closed).
    """
    try:
        files = {p.relative_to(REPO).as_posix(): sha256(p) for p in inputs(test_id)}
        lock = next((n for n in LOCKFILES if (REPO / n).is_file()), None)
        return {"files": files, "interpreter": interpreter(),
                "env": {k: v for k, v in sorted(os.environ.items())
                        if k.startswith(ENV_PREFIXES)},
                "lockfile": {lock: sha256(REPO / lock)} if lock else None}
    except (OSError, SyntaxError, ValueError, UnicodeDecodeError):
        return None


def input_hash(rec: dict | None) -> str | None:
    if rec is None:
        return None
    return hashlib.sha256(json.dumps(rec, sort_keys=True).encode()).hexdigest()


def record_path(test_id: str) -> Path:
    return CACHE / f"{test_id}.json"


def load(test_id: str) -> dict | None:
    try:
        return json.loads(record_path(test_id).read_text("utf-8"))
    except (OSError, ValueError):
        return None


def free_gib() -> float | None:
    """Available physical memory, or None when it cannot be measured."""
    try:
        if os.name == "nt":
            import ctypes

            class MS(ctypes.Structure):
                _fields_ = [("len", ctypes.c_ulong), ("load", ctypes.c_ulong),
                            ("total", ctypes.c_ulonglong), ("avail", ctypes.c_ulonglong),
                            ("tpf", ctypes.c_ulonglong), ("apf", ctypes.c_ulonglong),
                            ("tv", ctypes.c_ulonglong), ("av", ctypes.c_ulonglong),
                            ("ext", ctypes.c_ulonglong)]
            ms = MS()
            ms.len = ctypes.sizeof(MS)
            if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(ms)):
                return ms.avail / 2**30
            return None
        for line in Path("/proc/meminfo").read_text().splitlines():
            if line.startswith("MemAvailable:"):
                return int(line.split()[1]) / 2**20
    except (OSError, ValueError, AttributeError):
        pass
    return None


def fresh_enough(stamp, max_age_h: float, now: float | None = None) -> bool:
    """A pass expires: a hash cannot see the wall clock (MrsKnowledge R47).

    An unparsable or future timestamp is never reusable.
    """
    try:
        t = time.mktime(time.strptime(stamp, "%Y-%m-%dT%H:%M:%SZ")) - time.timezone
    except (TypeError, ValueError, OverflowError):
        return False
    age = (time.time() if now is None else now) - t
    return 0 <= age <= max_age_h * 3600


def discover() -> list[str]:
    return sorted(f"tests.{p.stem}" for p in (REPO / "tests").glob("test_*.py"))


def run(args) -> int:
    if not 0 < args.max_age_h <= 168:
        raise SystemExit("--max-age-h must be in (0, 168]")
    mods = args.modules or discover()
    deferred = dict(d.split("=", 1) if "=" in d else (d, "") for d in args.defer)
    for d, why in deferred.items():
        if not why.strip():
            raise SystemExit(f"--defer {d} needs a reason: MODULE=REASON")
    failed = 0
    CACHE.mkdir(exist_ok=True)
    for m in mods:
        if m in deferred:
            print(f"DEFERRED {m}: {deferred[m]} (not a pass)")
            continue
        rec = recipe(m)
        h = input_hash(rec)
        old = load(m)
        if (not args.force and h and old and old.get("input_hash") == h
                and old.get("result") == "pass"
                and fresh_enough(old.get("timestamp"), args.max_age_h)):
            print(f"cached   {m} (passed {old['timestamp']}, {old['duration_s']}s saved)")
            continue
        free = free_gib()
        if free is not None and free < args.min_free_gib:
            print(f"WAIT     {m}: {free:.1f} GiB free < {args.min_free_gib} GiB; not run")
            failed += 1
            continue
        t0 = time.monotonic()
        proc = subprocess.run([sys.executable, "-m", "unittest", m], cwd=REPO,
                              capture_output=True, text=True)
        dur = round(time.monotonic() - t0, 2)
        result = "pass" if proc.returncode == 0 else "fail"
        entry = {"schema": SCHEMA, "test_id": m, "input_hash": h,
                 "recipe": rec, "result": result, "duration_s": dur,
                 "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
        tmp = record_path(m).with_suffix(".tmp")
        tmp.write_text(json.dumps(entry, indent=1, sort_keys=True), "utf-8")
        os.replace(tmp, record_path(m))
        print(f"{result:<8} {m} ({dur}s)")
        if result != "pass":
            failed += 1
            sys.stdout.write(proc.stderr[-4000:])
    return 1 if failed else 0


def status(_args) -> int:
    for m in discover():
        old = load(m)
        if not old:
            print(f"never    {m}")
            continue
        fresh = (old.get("input_hash") == input_hash(recipe(m))
                 and fresh_enough(old.get("timestamp"), 24.0))
        print(f"{old['result'] if fresh else 'stale':<8} {m} ({old['timestamp']})")
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("modules", nargs="*")
    r.add_argument("--force", action="store_true", help="ignore cached passes")
    r.add_argument("--defer", action="append", default=[], metavar="MODULE=REASON")
    r.add_argument("--min-free-gib", type=float, default=1.5)
    r.add_argument("--max-age-h", type=float, default=24.0,
                   help="cached passes expire after this many hours (at most 168)")
    r.set_defaults(fn=run)
    sub.add_parser("status").set_defaults(fn=status)
    a = ap.parse_args(argv)
    return a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
