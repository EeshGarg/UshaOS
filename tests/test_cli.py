import contextlib
import io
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

    @unittest.skipIf(sys.platform == "linux", "host guard check is for non-target workstations")
    def test_live_apply_refused_on_workstation(self):
        code, out = run("apply", "--yes")
        self.assertNotEqual(code, 0)
        self.assertNotIn("applied", out)

    def test_fixture_requires_root(self):
        self.assertNotEqual(run("--fixture", "x.json", "plan")[0], 0)


if __name__ == "__main__":
    unittest.main()
