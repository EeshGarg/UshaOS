"""`ushaos verify` (backlog 34): sorting `rpm -Va` output into damage and expected edits."""

import json
import tempfile
import unittest
from pathlib import Path

from ushaos.verify import Change, classify, fs_type, parse, parse_mountinfo, report, ushaos_paths

# Real rpm -Va line shapes: flags, attribute column (often blank), path.
RPM_VA = """\
S.5....T.  c /etc/ssh/sshd_config
.......T.  c /etc/dnf/dnf.conf
S.5....T.    /usr/bin/ls
missing   c /etc/removed.conf
missing     /usr/lib64/libgone.so.1
.M.......  g /var/log/lastlog
.......T.    /usr/share/doc/a file with spaces
..?......    /usr/libexec/unreadable
S.5....T.  c /etc/xdg/kdeglobals
Unsatisfied dependencies for foo-1.0-1.fc45.x86_64:
	bar is needed by foo
"""


class ParseTests(unittest.TestCase):
    def test_line_shapes(self):
        got = parse(RPM_VA)
        self.assertEqual(len(got), 9)  # the dependency diagnostics are not file changes
        self.assertEqual(got[0], Change("S.5....T.", "c", "/etc/ssh/sshd_config"))
        self.assertEqual(got[2], Change("S.5....T.", "", "/usr/bin/ls"))
        self.assertEqual(got[3], Change("missing", "c", "/etc/removed.conf"))
        self.assertEqual(got[4], Change("missing", "", "/usr/lib64/libgone.so.1"))
        self.assertEqual(got[6].path, "/usr/share/doc/a file with spaces")

    def test_timestamps_and_untestable_are_not_damage(self):
        self.assertFalse(Change(".......T.", "", "/x").substantive)
        self.assertFalse(Change("..?......", "", "/x").substantive)
        self.assertTrue(Change("missing", "", "/x").substantive)


class ClassifyTests(unittest.TestCase):
    def test_groups(self):
        g = classify(parse(RPM_VA), {"/etc/xdg/kdeglobals"})
        self.assertEqual([c.path for c in g["unexpected"]], ["/usr/bin/ls", "/usr/lib64/libgone.so.1"])
        self.assertEqual([c.path for c in g["ushaos"]], ["/etc/xdg/kdeglobals"])
        self.assertEqual({c.path for c in g["config"]},
                         {"/etc/ssh/sshd_config", "/etc/removed.conf", "/var/log/lastlog"})
        text = report(g)
        self.assertTrue(text.startswith("2 unexpected changes to packaged files"))
        self.assertIn("unexpected: missing /usr/lib64/libgone.so.1", text)
        self.assertIn("dnf reinstall", text)

    def test_malformed_lines_are_not_changes(self):
        # Only a 9-character rpm flag field (or "missing") starts a file change.
        got = parse("abcdefghi    /etc/a\nS.5....T    /etc/b\nS.5....T.\nS.5....T.  c /etc/ok\n")
        self.assertEqual([c.path for c in got], ["/etc/ok"])
        # mountinfo lines without the " - " separator or a type are skipped, not fatal.
        mi = "1 2 3 4 /x rw\n5 6 7 8 /y rw -\n1 2 - btrfs /dev/vda3 rw\n22 1 0:21 / / rw shared:1 - btrfs /dev/vda3 rw\n"
        self.assertEqual(parse_mountinfo(mi), [("/", "btrfs")])

    def test_runtime_and_filesystems_without_permissions(self):
        # Seen on a fresh UshaOS image (ISO 51744506449).
        va = (".M.......    /boot/efi/EFI/BOOT\n......G..    /run/plasmalogin\n"
              ".M.......    /var/lib/plasmalogin\nS.5....T.    /boot/efi/EFI/fedora/shimx64.efi\n")
        mi = ("22 1 0:21 / / rw,relatime shared:1 - btrfs /dev/vda3 rw\n"
              "30 22 252:2 / /boot/efi rw,relatime shared:9 - vfat /dev/vda1 rw,fmask=0077\n")
        mounts = parse_mountinfo(mi)
        self.assertEqual(fs_type("/boot/efi/EFI/BOOT", mounts), "vfat")
        self.assertEqual(fs_type("/boot/efibar", mounts), "btrfs")
        g = classify(parse(va), set(), mounts)
        self.assertEqual([c.path for c in g["no-permissions"]], ["/boot/efi/EFI/BOOT"])
        self.assertEqual([c.path for c in g["runtime"]], ["/run/plasmalogin"])
        # A changed digest on the ESP is still damage, and so is a mode
        # change off it: only permission flags are excused, only there.
        self.assertEqual([c.path for c in g["unexpected"]],
                         ["/var/lib/plasmalogin", "/boot/efi/EFI/fedora/shimx64.efi"])
        # Without the mount table, nothing is excused by filesystem.
        self.assertIn("/boot/efi/EFI/BOOT", [c.path for c in classify(parse(va), set())["unexpected"]])

    def test_clean(self):
        text = report(classify(parse(".......T.  c /etc/x\n"), set()))
        self.assertTrue(text.startswith("no unexpected changes"))
        self.assertNotIn("reinstall", text)

    def test_ushaos_paths_from_journals(self):
        with tempfile.TemporaryDirectory() as d:
            tx = Path(d) / "20261225T000000000000Z-abc"
            tx.mkdir()
            (tx / "journal.json").write_text(json.dumps({"steps": [
                {"op": "file", "path": "/etc/a"}, {"op": "kde", "path": "/etc/xdg/b"},
                {"op": "install", "packages": ["vim"]}]}))
            bad = Path(d) / "broken"
            bad.mkdir()
            (bad / "journal.json").write_text("{not json")
            self.assertEqual(ushaos_paths(Path(d)), {"/etc/a", "/etc/xdg/b"})
            self.assertEqual(ushaos_paths(Path(d) / "absent"), set())


if __name__ == "__main__":
    unittest.main()
