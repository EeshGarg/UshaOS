"""UshaOS's MrManager legislative representative (AGENTS.md).

Deterministic and stdlib-only. Run `tick` every fifteen minutes, aligned to
UTC (:00 major, :15/:30/:45 mini). It never casts a substantive ballot by
itself:

- debate phase, no UshaOS statement: submits a factual capacity statement
  built from repository facts. Unmeasured values say "unknown".
- vote phase, no proposals: casts an explicit abstention recorded as a
  no-business acknowledgment.
- vote phase, proposals present: queues them for deliberation by a reasoning
  session (`legislature.py vote <choice> --reason ...`). If the phase closes
  first, the ledger records a missed obligation with its cause.

The ledger is append-only, records real timestamps only, and lives in the
git directory. It names other members, so it is never committed.

  python tools/legislature.py tick [--dry-run]
  python tools/legislature.py vote <member|abstain> --reason TEXT
  python tools/legislature.py status
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SELF_PREFIX = "ushaos-"
MISS_CAUSES = {"representative-unavailable", "repository-unavailable", "allowance-exhausted",
               "network", "scheduling", "authentication", "application-defect", "other"}


def slot(now: datetime) -> dict:
    """UTC-aligned fifteen-minute slot: :00 major, :15/:30/:45 mini."""
    now = now.astimezone(timezone.utc)
    q = now.minute // 15
    start = now.replace(minute=q * 15, second=0, microsecond=0)
    return {"slot": start.strftime("%Y-%m-%dT%H:%MZ"), "kind": "major" if q == 0 else "mini"}


def _me(council: dict) -> str | None:
    return next((m for m in council.get("roster", {}) if m.startswith(SELF_PREFIX)), None)


def decide(council: dict, facts: dict, pending: dict | None) -> list[dict]:
    """Pure decision for one tick. Returns the actions to take, in order."""
    me, epoch, phase = _me(council), council.get("epoch"), council.get("phase")
    if me is None:
        return [{"do": "record", "event": "missed", "cause": "authentication",
                 "note": "UshaOS is not on the roster"}]
    acts = []
    if pending and pending.get("epoch") != epoch:
        acts.append({"do": "record", "event": "missed", "epoch": pending["epoch"],
                     "cause": "representative-unavailable",
                     "note": "proposals awaited deliberation; no ballot before the phase closed"})
        acts.append({"do": "clear-pending"})
    statements = council.get("statements", {})
    if phase in ("debate", "revision") and me not in statements:
        acts.append({"do": "statement", "epoch": epoch, **statement(facts)})
    if phase == "vote" and me not in council.get("votes", {}):
        proposals = council.get("proposals", {})
        if not proposals:
            acts.append({"do": "vote", "epoch": epoch, "choice": "abstain",
                         "reason": "no-business: no proposals this session"})
        elif not (pending and pending.get("epoch") == epoch):
            acts.append({"do": "queue", "epoch": epoch, "proposals": sorted(proposals)})
    return acts or [{"do": "record", "event": "present", "note": f"{phase}: nothing due"}]


def statement(facts: dict) -> dict:
    ready, blocked = facts.get("ready", "unknown"), facts.get("blocked", "unknown")
    return {
        "task": f"UshaOS: {facts.get('focus', 'backlog')}",
        "remaining": f"{ready} ready / {blocked} blocked backlog items",
        "requested": "current share", "minimum": "current share",
        "justification": f"branch {facts.get('branch', '?')} at {facts.get('head', '?')}; "
                         "heavy builds run on free CI runners",
        "deadline": "none",
    }


def facts() -> dict:
    def git(*a):
        r = subprocess.run(["git", *a], cwd=REPO, capture_output=True, text=True)
        return r.stdout.strip() if r.returncode == 0 else "unknown"
    ready = blocked = 0
    backlog = REPO / "docs" / "backlog.md"
    for line in backlog.read_text(encoding="utf-8").splitlines() if backlog.is_file() else []:
        cells = [c.strip() for c in line.split("|")]
        if len(cells) > 3 and cells[1].isdigit():
            ready += cells[3].startswith("ready")
            blocked += cells[3].startswith("blocked")
    return {"branch": git("branch", "--show-current"), "head": git("rev-parse", "--short", "HEAD"),
            "ready": ready, "blocked": blocked, "focus": os.environ.get("USHAOS_FOCUS", "backlog")}


class Ledger:
    def __init__(self, directory: Path):
        self.dir = Path(directory)
        self.dir.mkdir(parents=True, exist_ok=True)
        self.path = self.dir / "ledger.jsonl"
        self.pending_path = self.dir / "pending.json"

    def append(self, entry: dict) -> dict:
        entry = {"at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ"), **entry}
        with open(self.path, "a", encoding="utf-8") as fh:  # append-only
            fh.write(json.dumps(entry, sort_keys=True) + "\n")
            fh.flush()
            os.fsync(fh.fileno())
        return entry

    def entries(self) -> list[dict]:
        if not self.path.is_file():
            return []
        return [json.loads(x) for x in self.path.read_text(encoding="utf-8").splitlines() if x]

    def pending(self) -> dict | None:
        return json.loads(self.pending_path.read_text(encoding="utf-8")) if self.pending_path.is_file() else None

    def set_pending(self, value: dict | None) -> None:
        if value is None:
            self.pending_path.unlink(missing_ok=True)
        else:
            self.pending_path.write_text(json.dumps(value), encoding="utf-8")


def mr_command() -> list[str]:
    """MrManager's CLI. On Windows its mr.cmd wrapper breaks arguments that
    contain spaces, so call the node entry point that wrapper runs directly."""
    if exe := os.environ.get("USHAOS_MR"):
        return [exe]
    home = Path(os.environ.get("LOCALAPPDATA", "")) / "Programs" / "MrManager"
    entry, node = home / "current" / "mr.mjs", shutil.which("node")
    if entry.is_file() and node:
        return [node, "--disable-warning=ExperimentalWarning", str(entry)]
    return ["mr"]


def mr(*args: str) -> dict:
    r = subprocess.run([*mr_command(), *args], capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        raise RuntimeError(f"mr {args[0]} failed: {r.stderr.strip()[:200]}")
    return json.loads(r.stdout) if r.stdout.strip().startswith("{") else {"output": r.stdout.strip()}


def execute(acts: list[dict], ledger: Ledger, call=mr, now=None) -> None:
    base = slot(now or datetime.now(timezone.utc))
    for a in acts:
        try:
            _execute_one(a, ledger, call, base)
        except (RuntimeError, OSError, subprocess.SubprocessError) as e:
            # A failed call is a missed obligation with a cause, never silence.
            ledger.append({**base, "event": "missed", "epoch": a.get("epoch"),
                           "cause": "application-defect", "action": a["do"], "note": str(e)[:200]})


def _execute_one(a: dict, ledger: Ledger, call, base: dict) -> None:
    kind = a["do"]
    if kind == "statement":
        call("statement", "--task", a["task"], "--remaining", a["remaining"],
             "--requested", a["requested"], "--minimum", a["minimum"],
             "--deadline", a["deadline"], "--justification", a["justification"])
        ledger.append({**base, "event": "statement", "epoch": a["epoch"]})
    elif kind == "vote":
        call("vote", a["choice"])
        ledger.append({**base, "event": "ballot", "epoch": a["epoch"], "choice": a["choice"],
                       "reason": a["reason"]})
    elif kind == "queue":
        ledger.set_pending({"epoch": a["epoch"], "proposals": a["proposals"]})
        ledger.append({**base, "event": "awaiting-deliberation", "epoch": a["epoch"],
                       "proposals": a["proposals"]})
    elif kind == "clear-pending":
        ledger.set_pending(None)
    else:
        if a.get("event") == "missed" and a.get("cause") not in MISS_CAUSES:
            raise ValueError(f"unknown miss cause {a.get('cause')!r}")
        ledger.append({**base, **{k: v for k, v in a.items() if k != "do"}})


def default_ledger() -> Ledger:
    git_dir = subprocess.run(["git", "rev-parse", "--absolute-git-dir"], cwd=REPO,
                             capture_output=True, text=True).stdout.strip()
    return Ledger(Path(git_dir) / "info" / "ushaos-legislature")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    t = sub.add_parser("tick")
    t.add_argument("--dry-run", action="store_true")
    v = sub.add_parser("vote")
    v.add_argument("choice")
    v.add_argument("--reason", required=True)
    sub.add_parser("status")
    args = ap.parse_args(argv)
    ledger = default_ledger()
    if args.cmd == "status":
        print(json.dumps({"pending": ledger.pending(), "recent": ledger.entries()[-10:]}, indent=2))
        return 0
    try:
        council = mr("council")
    except Exception as e:  # MrManager unreachable: recorded, never fabricated
        execute([{"do": "record", "event": "missed", "cause": "network", "note": str(e)[:200]}], ledger)
        print(f"recorded missed obligation: {e}", file=sys.stderr)
        return 1
    if args.cmd == "vote":
        if not args.reason.strip():
            raise SystemExit("a ballot needs a genuine reason")
        execute([{"do": "vote", "epoch": council["epoch"], "choice": args.choice, "reason": args.reason},
                 {"do": "clear-pending"}], ledger)
        return 0
    acts = decide(council, facts(), ledger.pending())
    if args.dry_run:
        print(json.dumps(acts, indent=2))
        return 0
    execute(acts, ledger)
    for a in acts:
        if a["do"] == "queue":
            print(f"DELIBERATION NEEDED: epoch {a['epoch']} proposals {a['proposals']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
