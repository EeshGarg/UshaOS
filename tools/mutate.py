"""Mutation testing for ushaos/: does the unit suite catch small, deliberate bugs?

Each mutant changes one spot in one module: a comparison flipped (== / !=,
< / >=, in / not in, is / is not), `and` / `or` swapped, a `not` dropped, or a
True / False constant flipped. A mutant is "killed" when the suite fails
against it and "survives" when the suite still passes. A survivor is behaviour
no test checks (or an equivalent mutant: review each one by hand).

    python tools/mutate.py --list            count the mutants
    python tools/mutate.py [--only K,...]    run them (all, or the given ids)

On a MrLAN worker, MRM_SHARD_INDEX / MRM_SHARD_COUNT split the mutants: shard i
runs every mutant k with k % count == i. Each shard works in its own temporary
copy of the repository; the checkout itself is never modified. Stdlib only.
Exit status: 0 when the unmutated suite passes (survivors are findings, not
errors), 2 for bad arguments, 3 when the unmutated suite already fails.
"""
from __future__ import annotations

import ast
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
TARGETS = "ushaos"
TIMEOUT_S = 180  # a mutant that hangs the suite counts as killed (timeout)
SWAP = {ast.Eq: ast.NotEq, ast.NotEq: ast.Eq, ast.Lt: ast.GtE, ast.GtE: ast.Lt,
        ast.LtE: ast.Gt, ast.Gt: ast.LtE, ast.In: ast.NotIn, ast.NotIn: ast.In,
        ast.Is: ast.IsNot, ast.IsNot: ast.Is}


def sites(tree: ast.AST):
    """Every mutation site in a fixed order: (node position, kind, description)."""
    out = []
    for pos, node in enumerate(ast.walk(tree)):
        if isinstance(node, ast.Compare) and type(node.ops[0]) in SWAP:
            a, b = type(node.ops[0]).__name__, SWAP[type(node.ops[0])].__name__
            out.append((pos, "cmp", f"{a} -> {b}"))
        elif isinstance(node, ast.BoolOp):
            out.append((pos, "bool", "And -> Or" if isinstance(node.op, ast.And) else "Or -> And"))
        elif isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.Not):
            out.append((pos, "not", "drop not"))
        elif isinstance(node, ast.Constant) and isinstance(node.value, bool):
            out.append((pos, "const", f"{node.value} -> {not node.value}"))
    return out


def mutate(source: str, pos: int, kind: str) -> str:
    tree = ast.parse(source)
    for p, node in enumerate(ast.walk(tree)):
        if p != pos:
            continue
        if kind == "cmp":
            node.ops[0] = SWAP[type(node.ops[0])]()
        elif kind == "bool":
            node.op = ast.Or() if isinstance(node.op, ast.And) else ast.And()
        elif kind == "not":
            node.op = ast.UAdd()  # placeholder, replaced below
        elif kind == "const":
            node.value = not node.value
        break
    if kind == "not":  # replace `not x` by `x`
        class Drop(ast.NodeTransformer):
            def visit_UnaryOp(self, n):
                self.generic_visit(n)
                return n.operand if isinstance(n.op, ast.UAdd) else n
        tree = Drop().visit(tree)
    return ast.unparse(ast.fix_missing_locations(tree))


def mutants(repo: Path = REPO):
    """All mutants in a stable order: (id, file, line, description, pos, kind)."""
    out = []
    for f in sorted((repo / TARGETS).glob("*.py")):
        rel = f.relative_to(repo).as_posix()
        tree = ast.parse(f.read_text(encoding="utf-8"))
        nodes = list(ast.walk(tree))
        for pos, kind, desc in sites(tree):
            out.append((len(out), rel, getattr(nodes[pos], "lineno", 0), desc, pos, kind))
    return out


def suite(cwd: Path) -> tuple[str, float]:
    env = dict(os.environ, USHAOS_PROP_SCALE="1", PYTHONDONTWRITEBYTECODE="1")
    t = time.monotonic()
    try:
        r = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-t", ".", "-f"],
                           cwd=cwd, env=env, capture_output=True, timeout=TIMEOUT_S)
        verdict = "survived" if r.returncode == 0 else "killed"
    except subprocess.TimeoutExpired:
        verdict = "killed(timeout)"
    return verdict, time.monotonic() - t


def shard(env) -> tuple[int, int]:
    i, n = env.get("MRM_SHARD_INDEX", "0"), env.get("MRM_SHARD_COUNT", "1")
    if not (i.isdigit() and n.isdigit()) or int(n) < 1 or int(i) >= int(n):
        raise ValueError(f"bad shard {i!r} of {n!r}")
    return int(i), int(n)


def main(argv: list[str]) -> int:
    all_m = mutants()
    if argv[:1] == ["--list"]:
        print(f"{len(all_m)} mutants in {TARGETS}/")
        return 0
    try:
        i, n = shard(os.environ)
        only = {int(x) for x in argv[1].split(",")} if argv[:1] == ["--only"] else None
    except (ValueError, IndexError) as e:
        print(f"mutate: {e}", file=sys.stderr)
        return 2
    mine = [m for m in all_m if (m[0] in only if only else m[0] % n == i)]
    with tempfile.TemporaryDirectory(prefix="ushaos-mutate-") as tmp:
        work = Path(tmp) / "repo"
        shutil.copytree(REPO, work, ignore=shutil.ignore_patterns(".git", "__pycache__", ".testcache", "*.iso", "NUL", ".mrlan-*"))
        base, secs = suite(work)
        print(f"mutate: shard {i}/{n}, {len(mine)} of {len(all_m)} mutants; unmutated suite "
              f"{'passes' if base == 'survived' else 'FAILS'} in {secs:.1f}s")
        if base != "survived":
            print("mutate: the unmutated suite fails here; mutants would prove nothing")
            return 3
        survived = 0
        for mid, rel, line, desc, pos, kind in mine:
            target = work / rel
            original = target.read_text(encoding="utf-8")
            try:
                target.write_text(mutate(original, pos, kind), encoding="utf-8")
                verdict, secs = suite(work)
            finally:
                target.write_text(original, encoding="utf-8")
            survived += verdict == "survived"
            print(f"MUTANT {mid} {rel}:{line} {desc}: {verdict} ({secs:.1f}s)", flush=True)
        print(f"mutate: {len(mine)} run, {len(mine) - survived} killed, {survived} survived")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
