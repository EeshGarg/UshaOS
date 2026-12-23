import contextlib
import io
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

    def test_fixture_requires_root(self):
        self.assertNotEqual(run("--fixture", "x.json", "plan")[0], 0)


if __name__ == "__main__":
    unittest.main()
