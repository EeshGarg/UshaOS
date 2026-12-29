import contextlib
import io
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

from ushaos import storage
from ushaos.cli import main

# A stand-in provider: behaves per its first argument, speaking the contract.
FAKE = r'''
import json, sys, pathlib
mode = sys.argv[1]
req = json.loads(sys.stdin.read())
pathlib.Path(sys.argv[2]).write_text(json.dumps(req))
rid = req["request_id"]
def ev(**kw):
    print(json.dumps({"schema": 1, "request_id": rid, **kw}), flush=True)
src = pathlib.Path(req["input"])
if mode == "silent":
    sys.exit(0)
if mode == "tamper":
    src.write_bytes(b"changed")
print(json.dumps({"schema": 1, "request_id": "someone-else", "event": "result", "status": "ok"}))
ev(event="progress", done_bytes=1, total_bytes=2)
if mode == "fail":
    ev(event="error", code="io", message="disk full", changed_files=False); sys.exit(1)
out = req["output"]
if out and mode != "noout":
    pathlib.Path(out).write_bytes(b"small")
ev(event="result", status="ok", input_bytes=1000, output_bytes=400, estimated=req["dry_run"],
   lossless=True, verified=(mode != "unverified" and req["operation"] != "estimate"))
'''


class StorageTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)
        (self.tmp / "fake.py").write_text(FAKE, encoding="utf-8")
        self.reg = self.tmp / "providers"
        self.reg.mkdir()
        self.file = self.tmp / "photo.png"
        self.file.write_bytes(b"x" * 1000)
        self.seen = self.tmp / "request.json"

    def provider(self, mode):
        (self.reg / "fake.json").write_text(json.dumps({
            "schema": 1, "id": "fake", "operations": list(storage.OPERATIONS),
            "command": [sys.executable, str(self.tmp / "fake.py"), mode, str(self.seen)]}), encoding="utf-8")

    def cli(self, *argv):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = main(["storage", *argv, "--providers", str(self.reg)])
        return code, out.getvalue()

    def test_without_a_provider_nothing_changes_and_it_says_so(self):
        (self.reg / "broken.json").write_text('{"schema": 1, "id": "x", "command": "rm -rf /"}', encoding="utf-8")
        code, out = self.cli("compress", str(self.file))
        self.assertEqual(code, 3)
        self.assertIn("No compression provider is installed", out)
        self.assertEqual(sorted(p.name for p in self.tmp.iterdir()),
                         ["fake.py", "photo.png", "providers"])

    def test_estimate_is_a_dry_run(self):
        self.provider("ok")
        code, out = self.cli("estimate", str(self.file))
        self.assertEqual(code, 0)
        self.assertIn("saves 60%", out)
        req = json.loads(self.seen.read_text())
        self.assertEqual((req["dry_run"], req["output"], req["lossless"]), (True, None, True))

    def test_compress_writes_a_new_verified_copy_and_never_over_a_file(self):
        self.provider("ok")
        taken = self.tmp / "photo.compressed.png"
        taken.write_bytes(b"user's own file")
        res = storage.run("compress", self.file, self.reg)
        self.assertEqual(Path(res["output"]).name, "photo.compressed-2.png")
        self.assertEqual(taken.read_bytes(), b"user's own file")
        self.assertEqual(self.file.read_bytes(), b"x" * 1000)

    def test_contract_breaches_are_failures(self):
        for mode, words in (("unverified", "not verified"), ("noout", "not verified"),
                            ("tamper", "changed the original"), ("silent", "no result"),
                            ("fail", "disk full")):
            self.file.write_bytes(b"x" * 1000)
            self.provider(mode)
            with self.assertRaisesRegex(storage.StorageError, words, msg=mode):
                storage.run("compress", self.file, self.reg)
            self.assertFalse(list(self.tmp.glob("photo.compressed*")), f"{mode}: an unusable copy stayed")

    def test_the_menu_runs_shipped_commands_only(self):
        overlay = Path(__file__).resolve().parent.parent / "image" / "overlay"
        menu = (overlay / "usr/share/kio/servicemenus/ushaos-storage.desktop").read_text(encoding="utf-8")
        execs = {line.split("=", 1)[1].split()[0] for line in menu.splitlines() if line.startswith("Exec=")}
        self.assertEqual(execs, {"ushaos-storage"})
        self.assertTrue((overlay / "usr/bin/ushaos-storage").is_file())
        self.assertNotIn("Restore", menu, "no restore until a provider offers one")


if __name__ == "__main__":
    unittest.main()
