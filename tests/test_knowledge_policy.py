"""Regression tests for the knowledge-authorization doctrine (ADR 0002)."""

import re
import subprocess
import sys
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "tools"))
import mrsk_guard  # noqa: E402


def status(principal_kind="project", comps=()):
    return {"principal": {"kind": principal_kind}, "compartments": list(comps)}


OWN = {"alias": "own", "kind": "project", "access": "admin"}
SHARED = {"alias": "org", "kind": "shared", "access": "read"}
PUBLIC = {"alias": "pub", "kind": "public", "access": "read"}
FOREIGN = {"alias": "zz-foreign-1", "kind": "project", "access": "read"}


class GuardTests(unittest.TestCase):
    def test_project_scoped_credential_allowed(self):
        self.assertEqual(mrsk_guard.evaluate(status(comps=[OWN, SHARED, PUBLIC])), ("own", []))

    def test_machine_wide_reader_refused(self):
        # Read-only is an operation permission, not clearance.
        _, v = mrsk_guard.evaluate(status("agent", [SHARED, PUBLIC, FOREIGN]))
        self.assertTrue(any("not project-scoped" in x for x in v))
        self.assertTrue(any("without an explicit grant" in x for x in v))

    def test_foreign_compartment_needs_explicit_grant(self):
        comps = [OWN, SHARED, FOREIGN]
        self.assertTrue(mrsk_guard.evaluate(status(comps=comps))[1])
        self.assertEqual(mrsk_guard.evaluate(status(comps=comps), {"zz-foreign-1"})[1], [])

    def test_granted_compartment_limited_to_read(self):
        comps = [OWN, {**FOREIGN, "access": "contribute"}]
        self.assertTrue(mrsk_guard.evaluate(status(comps=comps), {"zz-foreign-1"})[1])

    def test_admin_on_several_projects_refused(self):
        _, v = mrsk_guard.evaluate(status(comps=[OWN, {**FOREIGN, "access": "admin"}]))
        self.assertTrue(v)

    def test_violation_messages_do_not_name_compartments(self):
        # Errors must not disclose another compartment's existence or alias.
        _, v = mrsk_guard.evaluate(status("agent", [FOREIGN, {**FOREIGN, "alias": "secret-x"}]))
        self.assertFalse(any("zz-foreign-1" in x or "secret-x" in x for x in v))

    def test_contributions_bound_to_own_compartment_only(self):
        out = mrsk_guard.bind_contributions([{"compartment": mrsk_guard.PLACEHOLDER_ALIAS}], "own")
        self.assertEqual(out, [{"compartment": "own"}])
        with self.assertRaises(mrsk_guard.PolicyViolation):
            mrsk_guard.bind_contributions({"compartment": "other"}, "own")


class RepositoryHygieneTests(unittest.TestCase):
    ALIAS = re.compile(r"\bp-[0-9a-f]{6}\b")

    def test_no_compartment_alias_committed(self):
        try:
            files = subprocess.run(["git", "ls-files", "-z"], cwd=REPO, capture_output=True,
                                   text=True, check=True).stdout.split("\0")
        except (OSError, subprocess.CalledProcessError):
            # No usable git (e.g. minimal containers): scan the whole tree, a superset.
            files = [str(p.relative_to(REPO)) for p in REPO.rglob("*")
                     if p.is_file() and ".git" not in p.relative_to(REPO).parts]
        leaks = []
        for f in files:
            if not f:
                continue
            p = REPO / f
            try:
                text = p.read_text(encoding="utf-8")
            except (UnicodeDecodeError, OSError):
                continue
            if self.ALIAS.search(text):
                leaks.append(f)
        self.assertEqual(leaks, [], "opaque compartment aliases must not be committed")

    def test_prepared_contributions_use_placeholder(self):
        import json
        docs = json.loads((REPO / "docs/knowledge/contributions.json").read_text(encoding="utf-8"))
        self.assertEqual({d["compartment"] for d in docs}, {mrsk_guard.PLACEHOLDER_ALIAS})


if __name__ == "__main__":
    unittest.main()
