"""Least-privilege gate for UshaOS's use of MrsKnowledge (owner doctrine, ADR 0002).

Before any MrsKnowledge operation, check what the credential can actually reach.
UshaOS proceeds only with a project-scoped credential: admin on exactly one
project compartment (its own), read on shared/public compartments, and read
on other project compartments only when that compartment's grant is listed in
the local, uncommitted grants file. Anything broader is refused, never used
for convenience.

  python tools/mrsk_guard.py check
  python tools/mrsk_guard.py search <terms...>     (own compartment only)
  python tools/mrsk_guard.py history <path>        (own compartment only)
  python tools/mrsk_guard.py contribute <file.json> (fills the own alias)
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
# Grants name other projects' opaque aliases, so they never enter Git history.
GRANTS_FILE = REPO / ".git" / "info" / "ushaos-mrsk-grants.json"
PLACEHOLDER_ALIAS = "pending-owner-alias"
SHARED_KINDS = {"shared", "public"}


class PolicyViolation(RuntimeError):
    pass


def evaluate(status: dict, grants: set[str] = frozenset()) -> tuple[str, list[str]]:
    """Return (own compartment alias, violations). Pure; tested from fixtures."""
    violations = []
    principal = status.get("principal") or {}
    if principal.get("kind") != "project":
        violations.append(f"credential is not project-scoped (kind={principal.get('kind')!r})")
    comps = status.get("compartments") or []
    own = [c for c in comps if c.get("kind") == "project" and c.get("access") == "admin"]
    if len(own) != 1:
        violations.append(f"expected admin on exactly one own compartment, found {len(own)}")
    own_alias = own[0]["alias"] if len(own) == 1 else ""
    for c in comps:
        if c.get("alias") == own_alias or c.get("access") in (None, "none"):
            continue
        if c.get("kind") in SHARED_KINDS:
            if c.get("access") != "read":
                violations.append(f"unexpected {c.get('access')} access on a {c.get('kind')} compartment")
        elif c.get("alias") not in grants:
            violations.append("credential can reach another project's compartment without an explicit grant")
        elif c.get("access") != "read":
            violations.append("granted foreign compartment exposes more than read access")
    return own_alias, sorted(set(violations))


def bind_contributions(docs, own: str) -> list[dict]:
    """Point prepared contributions at the own compartment; refuse any other target."""
    docs = docs if isinstance(docs, list) else [docs]
    for doc in docs:
        if doc.get("compartment") not in (PLACEHOLDER_ALIAS, own):
            raise PolicyViolation("contributions may only target this project's compartment")
    return [{**doc, "compartment": own} for doc in docs]


def _discovery() -> dict:
    base = os.environ.get("LOCALAPPDATA", "")
    return json.loads(Path(base, "MrsKnowledge", "discovery.json").read_text(encoding="utf-8"))


def _mrs(*args: str) -> dict | list:
    d = _discovery()
    env = {k: v for k, v in os.environ.items() if k not in ("MRS_TOKEN", "MRS_TOKEN_FILE")}
    # Calling node with the entry directly avoids bin/mrs.cmd's quoting of spaced paths.
    cmd = [d["cli"]["node"], "--disable-warning=ExperimentalWarning", d["cli"]["entry"], *args]
    r = subprocess.run(cmd, cwd=REPO, env=env, capture_output=True, text=True, check=False)
    if r.returncode != 0:
        raise RuntimeError(f"mrs {args[0]} failed ({r.returncode})")
    return json.loads(r.stdout)


def _grants() -> set[str]:
    return set(json.loads(GRANTS_FILE.read_text(encoding="utf-8"))) if GRANTS_FILE.is_file() else set()


def checked_alias() -> str:
    own, violations = evaluate(_mrs("status"), _grants())
    if violations:
        raise PolicyViolation("; ".join(violations))
    return own


def main(argv: list[str]) -> int:
    if not argv or argv[0] not in ("check", "search", "history", "contribute"):
        print(__doc__, file=sys.stderr)
        return 2
    try:
        own = checked_alias()
    except PolicyViolation as e:
        print(f"refused (knowledge policy): {e}", file=sys.stderr)
        return 3
    cmd, rest = argv[0], argv[1:]
    if cmd == "check":
        print("ok: project-scoped credential")
        return 0
    if cmd in ("search", "history"):
        out = _mrs(cmd, *rest, "--compartment", own)
    else:
        try:
            docs = bind_contributions(json.loads(Path(rest[0]).read_text(encoding="utf-8")), own)
        except PolicyViolation as e:
            print(f"refused (knowledge policy): {e}", file=sys.stderr)
            return 3
        with tempfile.TemporaryDirectory() as td:
            p = Path(td, "contribution.json")
            p.write_text(json.dumps(docs), encoding="utf-8")
            out = _mrs("contribute", str(p))
    print(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
