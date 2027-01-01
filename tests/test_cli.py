import contextlib
import io
import json
import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

from ushaos.cli import main

FIXTURE = Path(__file__).resolve().parent / "fixtures" / "fedora-kde-41"


def run(*argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        try:
            code = main(list(argv))
        except SystemExit as e:
            code = e.code
    return code, out.getvalue()


class CliTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        shutil.copytree(FIXTURE, self.tmp / "fx")
        self.fx = ["--fixture", str(self.tmp / "fx" / "state.json"), "--root", str(self.tmp / "fx" / "root")]

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_fixture_apply_history_rollback(self):
        self.assertEqual(run(*self.fx, "apply")[0], 0)
        code, out = run(*self.fx, "plan")
        self.assertIn("no changes", out)
        self.assertIn("complete", run(*self.fx, "history")[1])
        self.assertEqual(run(*self.fx, "rollback")[0], 0)
        self.assertIn("rolled-back", run(*self.fx, "history")[1])

    def test_history_of_one_transaction_names_each_change(self):
        self.assertEqual(run(*self.fx, "apply", "--enable", "lexe")[0], 0)
        name = run(*self.fx, "history")[1].split()[0]
        code, out = run(*self.fx, "history", name)
        self.assertEqual(code, 0)
        self.assertIn("/etc/ushaos/release (created)", out)
        self.assertIn("/etc/xdg/kdeglobals (changed)", out)
        self.assertRegex(out, r"(?m)^install .*\bfastfetch\b")
        self.assertEqual(run(*self.fx, "history", "no-such")[0], 1)

    def test_revert_returns_to_plain_fedora(self):
        before = (self.tmp / "fx" / "state.json").read_bytes()
        self.assertEqual(run(*self.fx, "apply")[0], 0)
        self.assertEqual(run(*self.fx, "apply", "--enable", "lexe")[0], 0)
        code, out = run(*self.fx, "revert")
        self.assertEqual(code, 0)
        self.assertIn("reverted to plain Fedora", out)
        self.assertNotIn("complete ", run(*self.fx, "history")[1])
        self.assertEqual(sorted(json.loads((self.tmp / "fx" / "state.json").read_bytes())["packages"]),
                         sorted(json.loads(before)["packages"]))
        self.assertIn("nothing to revert", run(*self.fx, "revert")[1])

    def test_apply_confirm_rolls_back_unless_confirmed(self):
        """Commit-confirm (backlog 44): the timer's rollback restores the
        original bytes when nobody confirmed, and does nothing after confirm."""
        before = (self.tmp / "fx" / "state.json").read_bytes()
        code, out = run(*self.fx, "apply", "--confirm", "10")
        self.assertEqual(code, 0, out)
        self.assertIn("rollback --if-unconfirmed", out)
        code, out = run(*self.fx, "rollback", "--if-unconfirmed")
        self.assertEqual(code, 0, out)
        self.assertEqual(sorted(json.loads((self.tmp / "fx" / "state.json").read_bytes())["packages"]),
                         sorted(json.loads(before)["packages"]))
        self.assertEqual(run(*self.fx, "apply", "--confirm", "10")[0], 0)
        self.assertIn("kept", run(*self.fx, "confirm")[1])
        self.assertIn("nothing to roll back", run(*self.fx, "rollback", "--if-unconfirmed")[1])
        self.assertEqual(json.loads(run(*self.fx, "plan", "--json")[1])["actions"], [], "confirmed stays applied")
        self.assertEqual(run(*self.fx, "apply", "--confirm", "0")[0], 2)

    def test_bare_plan_follows_the_applied_profile(self):
        """An edition keeps planning against itself: a bare `plan` after
        applying server must not plan the desktop."""
        self.assertEqual(run(*self.fx, "apply", "--profile", "server")[0], 0)
        code, out = run(*self.fx, "plan", "--json")
        self.assertEqual((code, json.loads(out)["actions"]), (0, []), out)
        self.assertIn("vm on", run(*self.fx, "features")[1])

    def test_switch_changes_profile_keeps_features_and_reverts_clean(self):
        before = (self.tmp / "fx" / "state.json").read_bytes()
        self.assertEqual(run(*self.fx, "apply", "--enable", "lexe")[0], 0)
        for target in ("base", "desktop"):
            code, out = run(*self.fx, "switch", target)
            self.assertEqual(code, 0, out)
            self.assertIn(f"switched to {target}", out)
            code, out = run(*self.fx, "plan", "--profile", target, "--json")
            plan = json.loads(out)
            self.assertEqual(plan["actions"], [], f"{target}: re-plan must be empty")
            self.assertIn("lexe", plan["features"], "an enabled feature survives a switch")
        self.assertEqual(run(*self.fx, "switch", "no-such-profile")[0], 2)
        self.assertEqual(run(*self.fx, "revert")[0], 0)
        self.assertEqual(sorted(json.loads((self.tmp / "fx" / "state.json").read_bytes())["packages"]),
                         sorted(json.loads(before)["packages"]))

    def test_desktop_switch_installs_sets_session_and_reverts(self):
        # Chameleon (ADR 0020): one transaction installs the environment and
        # sets the login default; switching back keeps it; revert undoes all.
        conf = self.tmp / "fx" / "root" / "etc" / "plasmalogin.conf"
        self.assertEqual(run(*self.fx, "apply")[0], 0)
        code, out = run(*self.fx, "desktop")
        self.assertEqual(code, 0)
        self.assertIn("kde    installed  (default)", out.splitlines())
        code, out = run(*self.fx, "desktop", "i3")
        self.assertEqual(code, 0, out)
        self.assertIn("Sway", out)
        self.assertIn("PreselectedSession=sway.desktop", conf.read_text())
        self.assertIn("sway", json.loads((self.tmp / "fx" / "state.json").read_bytes())["packages"])
        self.assertEqual(run(*self.fx, "desktop", "sway", "--remove")[0], 2, "the default is never removed")
        self.assertEqual(run(*self.fx, "desktop", "kde")[0], 0)
        self.assertIn("PreselectedSession=plasma.desktop", conf.read_text())
        self.assertIn("sway   installed", run(*self.fx, "desktop")[1])
        self.assertEqual(run(*self.fx, "desktop", "sway", "--remove")[0], 0)
        self.assertNotIn("sway", json.loads((self.tmp / "fx" / "state.json").read_bytes())["packages"])
        self.assertEqual(run(*self.fx, "desktop", "plan9")[0], 2)
        self.assertEqual(run(*self.fx, "revert")[0], 0)
        self.assertFalse(conf.exists(), "revert removes the file UshaOS created")

    def test_features_lists_opt_ins_and_follows_apply(self):
        code, out = run(*self.fx, "features")
        self.assertEqual(code, 0)
        self.assertIn("brave on", out.splitlines(), "a desktop default (ADR 0019)")
        self.assertIn("vm off", out.splitlines())
        self.assertEqual(run(*self.fx, "apply", "--enable", "vm")[0], 0)
        self.assertIn("vm on", run(*self.fx, "features")[1].splitlines())

    def test_verify_attributes_files_ushaos_wrote(self):
        plan = json.loads(run(*self.fx, "plan", "--json")[1])
        written = next(a["path"] for a in plan["actions"] if a["op"] in ("file", "kde"))
        self.assertEqual(run(*self.fx, "apply")[0], 0)
        va = self.tmp / "va.txt"
        va.write_text(f"S.5....T.    {written}\n.......T.  c /etc/x\n")
        code, out = run(*self.fx, "verify", "--from", str(va))
        self.assertEqual(code, 0, out)
        self.assertIn("1 written by UshaOS", out)
        va.write_text(f"S.5....T.    {written}\nS.5....T.    /usr/bin/ls\n")
        code, out = run(*self.fx, "verify", "--from", str(va))
        self.assertEqual(code, 1)
        self.assertIn("unexpected: S.5....T. /usr/bin/ls", out)
        self.assertEqual(run(*self.fx, "verify")[0], 2)  # a fixture has no rpm database

    def test_live_changes_refused_unless_root_target_and_yes(self):
        import argparse
        from unittest import mock
        from ushaos import cli
        on_target = sys.platform == "linux" and os.geteuid() == 0
        if not on_target:  # this host is never a valid live target
            with self.assertRaises(SystemExit):
                cli._guard_live(argparse.Namespace(yes=True), live=True)
        with mock.patch.object(cli.sys, "platform", "linux"), \
             mock.patch.object(cli.os, "geteuid", create=True, return_value=0):
            with self.assertRaises(SystemExit):  # root on target, but no --yes
                cli._guard_live(argparse.Namespace(yes=False), live=True)
            cli._guard_live(argparse.Namespace(yes=True), live=True)  # allowed
        cli._guard_live(argparse.Namespace(yes=False), live=False)  # fixtures never guarded

    def test_exit_code_contract(self):
        """0 ok, 1 refused or not found, 2 manifest error, 3 incompatible, 4 apply failed."""
        from ushaos import apply as tx
        from ushaos.probe import FixtureProbe
        self.assertEqual(run(*self.fx, "profiles")[0], 0)
        self.assertEqual(run(*self.fx, "plan")[0], 0)
        self.assertEqual(run(*self.fx, "rollback")[0], 1)  # nothing to roll back
        self.assertEqual(run(*self.fx, "plan", "--profile", "nope")[0], 2)
        code, out = run(*self.fx, "plan", "--enable", "lxe")
        self.assertEqual(code, 3)
        self.assertIn("unknown feature 'lxe'", out)
        probe = FixtureProbe(self.tmp / "fx" / "state.json", self.tmp / "fx" / "root")
        with tx.exclusive(probe):  # another transaction holds the lock
            self.assertEqual(run(*self.fx, "apply")[0], 4)
        self.assertEqual(run(*self.fx, "history")[1], "", "the refused apply must leave no transaction")
        self.assertEqual(run(*self.fx, "apply")[0], 0)
        self.assertEqual(run(*self.fx, "rollback", "no-such-tx")[0], 1)

    def test_status_names_the_running_change_and_an_interrupted_one(self):
        from ushaos import apply as tx
        from ushaos.probe import FixtureProbe
        self.assertEqual(run(*self.fx, "status"), (0, "idle\n"))
        probe = FixtureProbe(self.tmp / "fx" / "state.json", self.tmp / "fx" / "root")
        self.assertEqual(run(*self.fx, "apply", "--yes")[0], 0)
        t = tx.list_transactions(probe)[-1]
        j = json.loads((t / "journal.json").read_text())
        j["status"] = "running"  # as a run killed midway leaves it
        (t / "journal.json").write_text(json.dumps(j))
        code, out = run(*self.fx, "status")
        self.assertIn(f"interrupted {t.name}", out)
        self.assertIn(f"ushaos rollback {t.name}", out)

    def test_lock_excludes_another_process(self):
        import subprocess
        holder = (
            "import sys; from pathlib import Path; from ushaos import apply as tx;"
            "from ushaos.probe import FixtureProbe;"
            "p = FixtureProbe(Path(sys.argv[1]), Path(sys.argv[2]));"
            "cm = tx.exclusive(p); cm.__enter__(); print('locked', flush=True); sys.stdin.readline()"
        )
        repo = Path(__file__).resolve().parent.parent
        child = subprocess.Popen([sys.executable, "-c", holder, self.fx[1], self.fx[3]], cwd=repo,
                                 stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
        try:
            self.assertEqual(child.stdout.readline().strip(), "locked")
            self.assertEqual(run(*self.fx, "apply")[0], 4)
            self.assertEqual(run(*self.fx, "rollback")[0], 1)  # nothing was applied
        finally:
            child.communicate("\n", timeout=30)
        self.assertEqual(run(*self.fx, "apply")[0], 0, "lock must be released when the holder exits")

    def test_plan_json_schema_is_stable(self):
        import json
        code, out = run(*self.fx, "plan", "--json")
        self.assertEqual(code, 0)
        doc = json.loads(out)
        self.assertEqual(sorted(doc), ["actions", "capabilities", "errors", "features", "layers",
                                       "plan_id", "profile", "released_packages"])
        self.assertRegex(doc["plan_id"], r"^[0-9a-f]{16}$")
        self.assertEqual({a["op"] for a in doc["actions"]}, {"install", "file", "kde"})

    def test_no_hardware_plans_for_no_particular_machine(self):
        # The hardware command reports what the probe found; --no-hardware (used
        # by image builds) must ignore it, so hardware-gated packages drop out.
        code, out = run(*self.fx, "hardware")
        self.assertEqual(code, 0)
        self.assertIn("power.battery", out.split())
        with_hw = json.loads(run(*self.fx, "plan", "--json")[1])
        code, out = run(*self.fx, "--no-hardware", "plan", "--json")
        self.assertEqual(code, 0)
        without = json.loads(out)
        self.assertIn("power.battery", with_hw["capabilities"])
        self.assertFalse([c for c in without["capabilities"] if not c.startswith("feature.")],
                         "only features, never the build host's hardware")
        pkgs = lambda doc: {p for a in doc["actions"] if a["op"] == "install" for p in a["packages"]}
        self.assertIn("powertop", pkgs(with_hw) - pkgs(without))

    def test_a_command_is_required(self):
        code, out = run(*self.fx)
        self.assertEqual(code, 2)
        self.assertIn("required", out)

    def test_fixture_requires_root(self):
        self.assertNotEqual(run("--fixture", "x.json", "plan")[0], 0)


if __name__ == "__main__":
    unittest.main()
