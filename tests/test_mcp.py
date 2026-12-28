import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
FIXTURE = Path(__file__).resolve().parent / "fixtures" / "fedora-kde-41"


def tree_bytes(root: Path) -> dict:
    return {p.relative_to(root).as_posix(): p.read_bytes() for p in sorted(root.rglob("*")) if p.is_file()}


class McpTests(unittest.TestCase):
    """The MCP server is read-only by design: a whole scripted session,
    malformed input included, must leave the system byte-for-byte unchanged."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        shutil.copytree(FIXTURE, self.tmp / "fx")

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def session(self, messages: list) -> list:
        lines = "".join((m if isinstance(m, str) else json.dumps(m)) + "\n" for m in messages)
        out = subprocess.run(
            [sys.executable, "-m", "ushaos", "--fixture", str(self.tmp / "fx" / "state.json"),
             "--root", str(self.tmp / "fx" / "root"), "mcp"],
            input=lines, capture_output=True, text=True, cwd=REPO, timeout=60, check=True)
        return [json.loads(line) for line in out.stdout.splitlines()]

    def test_enable_must_be_a_list_of_names(self):
        replies = self.session([
            {"jsonrpc": "2.0", "id": i, "method": "tools/call",
             "params": {"name": "plan", "arguments": {"enable": bad}}}
            for i, bad in enumerate(["lexe", ["lexe", 1], {"lexe": True}])])
        self.assertEqual(len(replies), 3)
        for r in replies:
            self.assertTrue(r["result"]["isError"], r)
            self.assertIn("enable must be a list", r["result"]["content"][0]["text"])

    def test_scripted_session_answers_and_changes_nothing(self):
        before = tree_bytes(self.tmp / "fx")
        replies = self.session([
            {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}},
            {"jsonrpc": "2.0", "method": "notifications/initialized"},
            {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
            {"jsonrpc": "2.0", "id": 3, "method": "tools/call",
             "params": {"name": "plan", "arguments": {"profile": "desktop", "enable": ["lexe"]}}},
            {"jsonrpc": "2.0", "id": 4, "method": "tools/call", "params": {"name": "history"}},
            {"jsonrpc": "2.0", "id": 5, "method": "tools/call", "params": {"name": "apply"}},
            {"jsonrpc": "2.0", "id": 6, "method": "tools/call",
             "params": {"name": "plan", "arguments": {"profile": "../../etc"}}},
            {"jsonrpc": "2.0", "id": 7, "method": "rollback"},
            "{not json",
        ])
        by_id = {r["id"]: r for r in replies}
        self.assertEqual(len(replies), 8, "the notification gets no reply")
        self.assertEqual(by_id[1]["result"]["serverInfo"]["name"], "ushaos")
        self.assertEqual({t["name"] for t in by_id[2]["result"]["tools"]},
                         {"plan", "hardware", "history", "profiles"})
        plan = by_id[3]["result"]["structuredContent"]
        self.assertTrue(plan["actions"], "the fixture is not yet configured")
        self.assertEqual(by_id[4]["result"]["structuredContent"], {"transactions": []})
        self.assertTrue(by_id[5]["result"]["isError"], "no tool can apply")
        for tool in by_id[2]["result"]["tools"]:  # clients may not invent arguments
            self.assertIs(tool["inputSchema"]["additionalProperties"], False, tool["name"])
        self.assertTrue(by_id[6]["result"]["isError"])
        self.assertEqual(by_id[7]["error"]["code"], -32601)
        self.assertEqual(by_id[None]["error"]["code"], -32700)
        self.assertEqual(tree_bytes(self.tmp / "fx"), before)


if __name__ == "__main__":
    unittest.main()
