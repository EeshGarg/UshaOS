"""`ushaos run` (backlog 39): priorities and limits become a user-scope systemd-run."""

import unittest

from ushaos.run import RunError, build_argv, properties
from tests.test_cli import run as cli


class PropertiesTests(unittest.TestCase):
    def test_limits(self):
        self.assertEqual(properties("low", memory="4G", cpus="0.5", cpu_set="0-3,6"),
                         ["CPUWeight=20", "IOWeight=20", "MemoryMax=4G", "CPUQuota=50%"])
        self.assertEqual(properties(), ["CPUWeight=100", "IOWeight=100"])

    def test_rejected(self):
        for kw in ({"priority": "realtime"}, {"memory": "4 G"}, {"memory": "0"}, {"memory": "4G;x"},
                   {"memory": "150%"}, {"cpus": "0"}, {"cpus": "-1"}, {"cpus": "two"}, {"cpus": "nan"},
                   {"cpu_set": "0-"}, {"cpu_set": "all"}):
            with self.assertRaises(RunError, msg=kw):
                properties(**kw)


class ArgvTests(unittest.TestCase):
    def test_user_scope_and_nice(self):
        argv = build_argv(["firefox", "--new-window"], priority="background", memory="2G")
        self.assertEqual(argv[:6], ["systemd-run", "--user", "--scope", "--quiet", "--collect", "--nice=19"])
        self.assertEqual(argv[-3:], ["--", "firefox", "--new-window"])
        self.assertIn("MemoryMax=2G", argv)
        self.assertNotIn("--nice=0", build_argv(["x"], priority="high"))

    def test_cpu_set_is_affinity_not_a_cgroup_property(self):
        argv = build_argv(["make"], cpu_set="0-3")
        self.assertEqual(argv[-5:], ["--", "taskset", "--cpu-list", "0-3", "make"])
        self.assertFalse(any(a.startswith("AllowedCPUs") for a in argv))

    def test_command_required(self):
        with self.assertRaises(RunError):
            build_argv([])

    def test_cli_dry_run(self):
        code, out = cli("run", "--priority", "low", "--cpus", "2", "--dry-run", "--", "make", "-j8")
        self.assertEqual(code, 0, out)
        self.assertEqual(out.strip(), "systemd-run --user --scope --quiet --collect --nice=10 "
                                      "-p CPUWeight=20 -p IOWeight=20 -p CPUQuota=200% -- make -j8")
        self.assertEqual(cli("run", "--memory", "lots", "--", "x")[0], 2)


if __name__ == "__main__":
    unittest.main()
