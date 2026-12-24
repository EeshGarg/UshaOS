"""ushaos-net (ADR 0009 step 2): the root helper's input handling, without root."""

import tempfile
import unittest
from pathlib import Path

from ushaos.netscope import CONFINE, PolicyError, build_argv, load_policy, parse_args, parse_policy


class PolicyTests(unittest.TestCase):
    def test_entries_are_normalized_and_deduplicated(self):
        text = "# LAN only\nallow 192.168.1.7/16\nallow localhost\n\nallow 192.168.0.0/16  # same\nallow ::1\n"
        self.assertEqual(parse_policy(text), ("192.168.0.0/16", "localhost", "::1/128"))

    def test_anything_but_allow_lines_is_refused(self):
        for bad in ("deny 10.0.0.0/8", "allow", "allow example.com", "allow 10.0.0.0/8 extra",
                    "allow any"):  # 'any' would silently undo the default deny
            with self.subTest(bad=bad), self.assertRaises(PolicyError):
                parse_policy(bad)

    def test_app_names_cannot_leave_the_policy_directory(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "lan.policy").write_text("allow 10.0.0.0/8\n", encoding="utf-8")
            self.assertEqual(load_policy("lan", Path(d)), ("10.0.0.0/8",))
            for bad in ("../etc/passwd", "Lan", "", ".hidden", "a/b"):
                with self.subTest(bad=bad), self.assertRaises(PolicyError):
                    load_policy(bad, Path(d))
            with self.assertRaises(PolicyError):
                load_policy("missing", Path(d))


class CommandTests(unittest.TestCase):
    def test_everything_not_allowed_is_denied(self):
        argv = build_argv(1000, "lan", ("10.0.0.0/8", "localhost"), {}, ["curl", "x"])
        self.assertEqual(argv[:4], ["systemd-run", "--scope", "--quiet", "--uid=1000"])
        props = [argv[i + 1] for i, a in enumerate(argv) if a == "-p"]
        self.assertEqual(props, ["IPAddressDeny=any", "IPAddressAllow=10.0.0.0/8 localhost"])
        self.assertEqual(argv[argv.index("--"):], ["--", "/usr/bin/env", "-i", CONFINE, "curl", "x"])

    def test_empty_policy_means_no_network(self):
        argv = build_argv(1000, "none", (), {}, ["app"])
        self.assertFalse(any(a.startswith("IPAddressAllow") for a in argv))
        self.assertIn("IPAddressDeny=any", argv)

    def test_never_runs_the_program_as_root(self):
        with self.assertRaises(PolicyError):
            build_argv(0, "lan", (), {}, ["app"])

    def test_only_display_variables_pass_and_cleanly(self):
        argv = build_argv(1000, "lan", (), {"DISPLAY": ":0", "LANG": "a\nLD_PRELOAD=x"}, ["app"])
        tail = argv[argv.index("-i") + 1:]
        self.assertEqual(tail, ["DISPLAY=:0", CONFINE, "app"])

    def test_arguments(self):
        uid, env, app, cmd = parse_args(["--env", "DISPLAY=:1", "--env", "LD_PRELOAD=/x",
                                         "lan", "--", "app", "--flag"], root_caller=False)
        self.assertEqual((uid, env, app, cmd), (None, {"DISPLAY": ":1"}, "lan", ["app", "--flag"]))
        self.assertEqual(parse_args(["--uid", "1000", "lan", "--", "a"], root_caller=True)[0], 1000)
        with self.assertRaises(PolicyError):  # a pkexec caller cannot choose another user
            parse_args(["--uid", "0", "lan", "--", "a"], root_caller=False)
        with self.assertRaises(PolicyError):
            parse_args(["lan", "app"], root_caller=False)


if __name__ == "__main__":
    unittest.main()
