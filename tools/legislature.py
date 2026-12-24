"""UshaOS's MrManager legislative representative (AGENTS.md).

Deterministic and stdlib-only. Run `tick` every fifteen minutes, aligned to
UTC (:00 major, :15/:30/:45 mini). It never casts a substantive ballot by
itself.

Legislature sessions (MrManager docs/LEGISLATURE.md, the ops that count
attendance):

- open session with no items: files `legislature_ack` with a capacity
  assessment from repository facts. Unmeasured values are omitted, so they
  record as unknown, never zero. Needs the live AI session id
  (`--rep-session` or MRM_REP_SESSION); a scheduled task has none, so without
  it nothing is filed and the obligation is reported unmet.
- open session with items: prints DELIBERATION NEEDED. A reasoning session
  reads them and casts `legislature.py ballot <session> <item> <choice> --reason`.

Hourly council (legacy statement/vote ops):

- debate phase, no UshaOS statement: submits a factual capacity statement
  built from repository facts. Unmeasured values say "unknown".
- vote phase, no proposals: casts an explicit abstention recorded as a
  no-business acknowledgment.
- vote phase, proposals present: queues them for deliberation by a reasoning
  session (`legislature.py vote <choice> --reason ...`). If the phase closes
  first, the ledger records a missed obligation with its cause.

The ledger is append-only, records real timestamps only, and lives in the
git directory. It names other members, so it is never committed.

  python tools/legislature.py tick [--rep-session ID] [--dry-run]
  python tools/legislature.py ballot <session> <item> <yes|no|abstain> --reason TEXT [--rep-session ID]
  python tools/legislature.py vote <member|abstain> --reason TEXT   (hourly council)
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


def decide_sessions(agenda: dict, facts: dict, rep_session: str | None) -> list[dict]:
    """Pure decision for the 15-minute legislature sessions."""
    acts = []
    for s in agenda.get("open", []):
        ob = s.get("your_obligations") or {}
        if not ob.get("on_roster"):
            continue
        if ob.get("ballots_needed"):  # items: a ballot on each, never automatic
            acts.append({"do": "deliberate", "session": s["session"], "items": list(ob["ballots_needed"]),
                         "phase": s.get("phase")})
        elif ob.get("ack_needed"):
            if rep_session:
                acts.append({"do": "ack", "session": s["session"], "rep_session": rep_session,
                             "capacity": capacity(facts)})
            else:
                acts.append({"do": "record", "event": "missed", "cause": "representative-unavailable",
                             "session": s["session"], "note": "ack needs a live AI session id (--rep-session)"})
    return acts


def capacity(facts: dict) -> dict:
    """Only what the repository shows. Allowance numbers are not measured here,
    so they are omitted and MrManager records them as unknown."""
    cap = {"compute": facts.get("compute", "unknown"), "surplus_deficit": "unknown",
           "bottleneck": "owner_decision" if facts.get("owner_blocked") else
           ("none" if isinstance(facts.get("ready"), int) and facts["ready"] > 0 else "unknown")}
    if isinstance(facts.get("ready"), int):
        cap["ready_work"] = facts["ready"]
    return cap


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
    ready = blocked = owner_blocked = 0
    backlog = REPO / "docs" / "backlog.md"
    for line in backlog.read_text(encoding="utf-8").splitlines() if backlog.is_file() else []:
        cells = [c.strip() for c in line.split("|")]
        if len(cells) > 3 and cells[1].isdigit():
            ready += cells[3].startswith("ready")
            blocked += cells[3].startswith("blocked")
            owner_blocked += cells[3].startswith("blocked") and "owner" in cells[3]
    return {"owner_blocked": owner_blocked, "compute": os.environ.get("USHAOS_COMPUTE", "unknown"),
            "branch": git("branch", "--show-current"), "head": git("rev-parse", "--short", "HEAD"),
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


def execute(acts: list[dict], ledger: Ledger, call=mr, now=None) -> list[dict]:
    """Runs the actions; returns the ones that failed (each recorded as missed)."""
    base, failed = slot(now or datetime.now(timezone.utc)), []
    for a in acts:
        try:
            _execute_one(a, ledger, call, base)
        except (RuntimeError, OSError, subprocess.SubprocessError) as e:
            failed.append({**a, "error": str(e)[:200]})
            # A failed call is a missed obligation with a cause, never silence.
            ledger.append({**base, "event": "missed", "epoch": a.get("epoch"),
                           "cause": "application-defect", "action": a["do"], "note": str(e)[:200]})
    return failed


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
    elif kind == "ack":
        call("legislature_ack", json.dumps({"rep_session": a["rep_session"], "session": a["session"],
                                            "capacity": a["capacity"]}))
        ledger.append({**base, "event": "ack", "session": a["session"], "capacity": a["capacity"]})
    elif kind == "ballot":
        call("legislature_ballot", json.dumps({"rep_session": a["rep_session"], "session": a["session"],
                                               "item": a["item"], "choice": a["choice"]}))
        ledger.append({**base, "event": "ballot", "session": a["session"], "item": a["item"],
                       "choice": a["choice"], "reason": a["reason"]})
    elif kind == "deliberate":
        ledger.append({**base, "event": "awaiting-deliberation", "session": a["session"], "items": a["items"]})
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
    t.add_argument("--rep-session", default=os.environ.get("MRM_REP_SESSION"))
    b = sub.add_parser("ballot")
    b.add_argument("session")
    b.add_argument("item")
    b.add_argument("choice", choices=["yes", "no", "abstain"])
    b.add_argument("--reason", required=True)
    b.add_argument("--rep-session", default=os.environ.get("MRM_REP_SESSION"))
    v = sub.add_parser("vote")
    v.add_argument("choice")
    v.add_argument("--reason", required=True)
    sub.add_parser("status")
    args = ap.parse_args(argv)
    ledger = default_ledger()
    if args.cmd == "status":
        print(json.dumps({"pending": ledger.pending(), "recent": ledger.entries()[-10:]}, indent=2))
        return 0
    if args.cmd == "ballot":
        if not args.reason.strip() or not args.rep_session:
            raise SystemExit("a ballot needs a genuine reason and the live session id (--rep-session)")
        execute([{"do": "ballot", "rep_session": args.rep_session, "session": args.session,
                  "item": args.item, "choice": args.choice, "reason": args.reason}], ledger)
        return 0
    status = 0
    if args.cmd == "tick":  # the 15-minute legislature: these ops count attendance
        try:
            agenda = mr("legislature_agenda")
        except Exception as e:
            execute([{"do": "record", "event": "missed", "cause": "network", "note": str(e)[:200]}], ledger)
            print(f"recorded missed obligation: {e}", file=sys.stderr)
            agenda, status = {}, 1
        acts = decide_sessions(agenda, facts(), args.rep_session)
        failed = []
        if args.dry_run:
            print(json.dumps(acts, indent=2))
        else:
            failed = execute(acts, ledger)
        for f in failed:
            print(f"FAILED {f['do']} {f.get('session', '')}: {f['error']}", file=sys.stderr)
            status = 1
        done = [a for a in acts if a not in [{k: v for k, v in f.items() if k != "error"} for f in failed]]
        for a in done:
            if a["do"] == "deliberate":
                print(f"DELIBERATION NEEDED: session {a['session']} ({a['phase']}) items {a['items']}")
            elif a["do"] == "ack":
                print(f"acknowledged {a['session']}")
            elif a.get("event") == "missed":
                print(f"attendance: obligation-unmet for {a['session']}: {a['note']}")
                status = 3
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
        return status
    execute(acts, ledger)
    for a in acts:
        if a["do"] == "queue":
            print(f"DELIBERATION NEEDED: council epoch {a['epoch']} proposals {a['proposals']}")
    return status


if __name__ == "__main__":
    sys.exit(main())
