import shutil
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

from tools import legislature as leg

ME, OTHER = "ushaos-000001", "member-zz000001"


def council(phase, **kw):
    return {"epoch": 7, "phase": phase, "roster": {ME: {"weight": 10}, OTHER: {"weight": 10}},
            "statements": {}, "proposals": {}, "votes": {}, **kw}


FACTS = {"branch": "b", "head": "h", "ready": 4, "blocked": 2}


class LegislatureTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.ledger = leg.Ledger(self.tmp)

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_fifteen_minute_utc_slots(self):
        cases = {(0, 0): ("T10:00Z", "major"), (14, 59): ("T10:00Z", "major"), (15, 0): ("T10:15Z", "mini"),
                 (30, 1): ("T10:30Z", "mini"), (59, 59): ("T10:45Z", "mini")}
        for (m, s), (start, kind) in cases.items():
            got = leg.slot(datetime(2026, 12, 23, 10, m, s, tzinfo=timezone.utc))
            self.assertEqual((got["slot"][10:], got["kind"]), (start, kind), (m, s))
        slots = {leg.slot(datetime(2026, 12, 23, h, m, tzinfo=timezone.utc))["slot"]
                 for h in range(24) for m in range(60)}
        self.assertEqual(len(slots), 96)

    def test_statement_once_in_debate_or_revision(self):
        for phase in ("debate", "revision"):
            [a] = leg.decide(council(phase), FACTS, None)
            self.assertEqual(a["do"], "statement")
            self.assertIn("4 ready / 2 blocked", a["remaining"])
        [a] = leg.decide(council("debate", statements={ME: {}}), FACTS, None)
        self.assertEqual(a["event"], "present")

    def test_no_business_is_an_explicit_abstention(self):
        [a] = leg.decide(council("vote"), FACTS, None)
        self.assertEqual((a["do"], a["choice"]), ("vote", "abstain"))
        self.assertIn("no-business", a["reason"])

    def test_real_proposals_are_never_auto_voted(self):
        acts = leg.decide(council("vote", proposals={OTHER: [{}]}), FACTS, None)
        self.assertEqual([a["do"] for a in acts], ["queue"])
        self.assertFalse(any(a["do"] == "vote" for a in acts))
        # already queued for this epoch: nothing new, still no ballot
        acts = leg.decide(council("vote", proposals={OTHER: [{}]}), FACTS, {"epoch": 7})
        self.assertFalse(any(a["do"] in ("vote", "queue") for a in acts))

    def test_no_duplicate_ballot(self):
        [a] = leg.decide(council("vote", votes={ME: "abstain"}), FACTS, None)
        self.assertEqual(a["event"], "present")

    def test_unresolved_deliberation_is_recorded_as_missed(self):
        acts = leg.decide(dict(council("debate"), epoch=8), FACTS, {"epoch": 7, "proposals": [OTHER]})
        missed = [a for a in acts if a.get("event") == "missed"]
        self.assertEqual((missed[0]["epoch"], missed[0]["cause"]), (7, "representative-unavailable"))
        self.assertIn({"do": "clear-pending"}, acts)

    def test_off_roster_is_an_authentication_miss(self):
        c = council("vote")
        c["roster"] = {OTHER: {}}
        [a] = leg.decide(c, FACTS, None)
        self.assertEqual((a["event"], a["cause"]), ("missed", "authentication"))

    def test_execute_calls_mr_and_ledger_is_append_only_and_monotonic(self):
        calls = []
        leg.execute(leg.decide(council("debate"), FACTS, None), self.ledger, call=lambda *a: calls.append(a))
        leg.execute(leg.decide(council("vote", statements={ME: {}}), FACTS, None), self.ledger,
                    call=lambda *a: calls.append(a))
        self.assertEqual([c[0] for c in calls], ["statement", "vote"])
        self.assertEqual(calls[1], ("vote", "abstain"))
        first = self.ledger.path.read_bytes()
        leg.execute([{"do": "record", "event": "present", "note": "x"}], self.ledger, call=None)
        self.assertTrue(self.ledger.path.read_bytes().startswith(first), "history is never rewritten")
        stamps = [e["at"] for e in self.ledger.entries()]
        self.assertEqual(stamps, sorted(stamps))
        self.assertEqual([e["event"] for e in self.ledger.entries()], ["statement", "ballot", "present"])

    def test_queue_and_restart_recovery(self):
        leg.execute(leg.decide(council("vote", proposals={OTHER: [{}]}), FACTS, None), self.ledger, call=None)
        restarted = leg.Ledger(self.tmp)  # a new process sees the durable queue
        self.assertEqual(restarted.pending()["epoch"], 7)

    def test_failed_call_is_recorded_as_missed(self):
        def broken(*a):
            raise RuntimeError("mr statement failed")
        leg.execute(leg.decide(council("debate"), FACTS, None), self.ledger, call=broken)
        [e] = self.ledger.entries()
        self.assertEqual((e["event"], e["cause"], e["action"]), ("missed", "application-defect", "statement"))

    def test_unknown_miss_cause_rejected(self):
        with self.assertRaises(ValueError):
            leg.execute([{"do": "record", "event": "missed", "cause": "felt-like-it"}], self.ledger, call=None)


def agenda(obligations, session="2026-12-24T19:15Z/mini"):
    return {"open": [{"session": session, "phase": "deliberation", "your_obligations": obligations}]}


class SessionTests(unittest.TestCase):
    """The 15-minute legislature ops that count attendance (MrManager LEGISLATURE.md)."""

    def test_no_business_is_acknowledged_with_known_capacity_only(self):
        [a] = leg.decide_sessions(agenda({"on_roster": True, "ack_needed": True}),
                                  {"ready": 1, "owner_blocked": 3}, "mcp-claude-1")
        self.assertEqual(a["do"], "ack")
        self.assertEqual(a["rep_session"], "mcp-claude-1")
        self.assertEqual(a["capacity"], {"compute": "unknown", "surplus_deficit": "unknown",
                                         "bottleneck": "owner_decision", "ready_work": 1})
        cap = leg.capacity({"ready": "unknown"})
        self.assertNotIn("ready_work", cap)  # unmeasured is omitted, never zero
        self.assertFalse(any(k.startswith("allowance") or k == "projection_pct" for k in cap))

    def test_items_are_never_balloted_automatically(self):
        [a] = leg.decide_sessions(agenda({"on_roster": True, "ballots_needed": ["s#1", "s#2"]}), FACTS, "mcp-1")
        self.assertEqual((a["do"], a["items"]), ("deliberate", ["s#1", "s#2"]))

    def test_without_a_live_session_nothing_is_filed(self):
        [a] = leg.decide_sessions(agenda({"on_roster": True, "ack_needed": True}), FACTS, None)
        self.assertEqual((a["do"], a["event"], a["cause"]), ("record", "missed", "representative-unavailable"))

    def test_attended_or_off_roster_sessions_need_nothing(self):
        for ob in ({"on_roster": True, "ack_needed": False}, {"on_roster": True, "ballots_needed": []},
                   {"on_roster": False}):
            self.assertEqual(leg.decide_sessions(agenda(ob), FACTS, "mcp-1"), [], ob)

    def test_ack_and_ballot_call_the_documented_ops(self):
        tmp = Path(tempfile.mkdtemp())
        try:
            calls = []
            leg.execute([{"do": "ack", "session": "S", "rep_session": "R", "capacity": {"compute": "unknown"}},
                         {"do": "ballot", "session": "S", "item": "S#1", "rep_session": "R", "choice": "no",
                          "reason": "r"}], leg.Ledger(tmp), call=lambda *a: calls.append(a))
            self.assertEqual([c[0] for c in calls], ["legislature_ack", "legislature_ballot"])
            import json
            self.assertEqual(json.loads(calls[1][1]), {"rep_session": "R", "session": "S", "item": "S#1", "choice": "no"})
        finally:
            shutil.rmtree(tmp)

    def test_failed_ack_is_reported_not_claimed(self):
        tmp = Path(tempfile.mkdtemp())
        try:
            def boom(*a):
                raise RuntimeError("E_FORBIDDEN")
            failed = leg.execute([{"do": "ack", "session": "S", "rep_session": "R", "capacity": {}}],
                                 leg.Ledger(tmp), call=boom)
            self.assertEqual([f["error"] for f in failed], ["E_FORBIDDEN"])
            self.assertEqual([e["event"] for e in leg.Ledger(tmp).entries()], ["missed"])
        finally:
            shutil.rmtree(tmp)


if __name__ == "__main__":
    unittest.main()
