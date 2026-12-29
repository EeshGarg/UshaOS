import json
import os
import shutil
import tempfile
import unittest
from pathlib import Path

from tests.test_cli import FIXTURE, run
from ushaos.health import decide


class DecideTests(unittest.TestCase):
    """Backlog 45: which transaction a failing boot is blamed on, and when."""

    def test_first_run_makes_the_current_transaction_the_baseline(self):
        # Even a failing first boot must not roll back the image's own transaction.
        self.assertEqual(decide({}, "t1", healthy=False), ({"good": "t1", "failures": 0}, "baseline"))

    def test_a_healthy_boot_accepts_the_latest_transaction(self):
        self.assertEqual(decide({"good": "t1", "pending": "t2", "failures": 2}, "t2", healthy=True),
                         ({"good": "t2", "failures": 0}, "green"))

    def test_failures_without_a_new_transaction_roll_nothing_back(self):
        for latest in ("t1", None):
            self.assertEqual(decide({"good": "t1", "failures": 0}, latest, healthy=False)[1], "red")

    def test_a_new_transaction_is_rolled_back_after_max_failures_in_a_row(self):
        state, actions = {"good": "t1"}, []
        for _ in range(3):
            state, action = decide(state, "t2", healthy=False, max_failures=3)
            actions.append(action)
        self.assertEqual(actions, ["counting", "counting", "rollback"])
        self.assertEqual(state, {"good": "t1", "failures": 0, "rolled_back": "t2"})

    def test_a_newer_transaction_starts_its_own_count(self):
        state, _ = decide({"good": "t1"}, "t2", healthy=False)
        state, action = decide(state, "t3", healthy=False)
        self.assertEqual((state["failures"], action), (1, "counting"))


@unittest.skipIf(os.name != "posix", "runs a check script")
class BootHealthCliTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)
        shutil.copytree(FIXTURE, self.tmp / "fx")
        self.root = self.tmp / "fx" / "root"
        self.fx = ["--fixture", str(self.tmp / "fx" / "state.json"), "--root", str(self.root)]

    def failing_check(self, present: bool):
        c = self.root / "etc/ushaos/health/required.d/10-fails"
        if present:
            c.parent.mkdir(parents=True, exist_ok=True)
            c.write_text("#!/bin/sh\nexit 1\n", encoding="utf-8")
            c.chmod(0o755)
        else:
            c.unlink()

    def test_a_transaction_that_keeps_failing_boots_is_rolled_back(self):
        self.assertEqual(run(*self.fx, "apply")[0], 0)
        self.assertIn("baseline", run(*self.fx, "boot-health")[1])
        before = (self.tmp / "fx" / "state.json").read_bytes()
        self.assertEqual(run(*self.fx, "apply", "--enable", "lexe")[0], 0)
        self.failing_check(True)
        outs = [run(*self.fx, "boot-health", "--max-failures", "2") for _ in range(2)]
        self.assertEqual([code for code, _ in outs], [1, 1])
        self.assertIn("counting (1 of 2)", outs[0][1])
        self.assertIn("rolling back", outs[1][1])
        self.assertEqual(json.loads((self.tmp / "fx" / "state.json").read_bytes())["packages"],
                         json.loads(before)["packages"], "the lexe transaction is undone")
        history = run(*self.fx, "history")[1].splitlines()
        self.assertEqual([line.split()[1] for line in history], ["complete", "rolled-back"],
                         "the baseline transaction is kept")
        # Still failing, but nothing new to blame: no further rollback.
        self.assertIn("unhealthy: red", run(*self.fx, "boot-health", "--max-failures", "2")[1])
        self.failing_check(False)
        self.assertEqual(run(*self.fx, "boot-health")[0], 0)

    def add_check(self, kind, name, body, executable=True):
        c = self.root / f"etc/ushaos/health/{kind}.d/{name}"
        c.parent.mkdir(parents=True, exist_ok=True)
        c.write_text(f"#!/bin/sh\n{body}\n", encoding="utf-8")
        c.chmod(0o755 if executable else 0o644)

    def test_only_required_executable_checks_decide_the_boot(self):
        self.add_check("required", "10-passes", "exit 0")
        self.add_check("required", "20-not-executable", "exit 1", executable=False)
        self.add_check("wanted", "30-fails", "exit 1")
        code, out = run(*self.fx, "boot-health")
        self.assertEqual(code, 0, out)
        self.assertIn("required 10-passes ok", out)
        self.assertIn("wanted 30-fails warn", out)
        self.assertNotIn("20-not-executable", out)
        self.add_check("required", "40-fails", "exit 1")
        code, out = run(*self.fx, "boot-health")
        self.assertEqual(code, 1)
        self.assertIn("required 40-fails FAIL", out)

    def test_a_fixture_rollback_never_reboots_the_host(self):
        from unittest import mock
        self.assertEqual(run(*self.fx, "apply")[0], 0)
        run(*self.fx, "boot-health")
        self.assertEqual(run(*self.fx, "apply", "--enable", "lexe")[0], 0)
        self.failing_check(True)
        import subprocess
        real, reboots = subprocess.run, []

        def fake(cmd, *a, **kw):  # record a reboot instead of performing it
            if "reboot" in cmd:
                reboots.append(cmd)
                return subprocess.CompletedProcess(cmd, 0)
            return real(cmd, *a, **kw)
        with mock.patch("subprocess.run", fake):
            out = run(*self.fx, "boot-health", "--max-failures", "1", "--reboot")[1]
        self.assertIn("rolling back", out)
        self.assertEqual(reboots, [])

    def test_max_failures_must_be_positive(self):
        self.assertEqual(run(*self.fx, "boot-health", "--max-failures", "0")[0], 2)
