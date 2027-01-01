import json
import os
import shutil
import stat
import tempfile
import unittest
from pathlib import Path

from tools import image
from ushaos.manifest import load_profile

REPO = Path(__file__).resolve().parent.parent

LIVE = '''<image>
	<preferences profiles="LiveInstall" arch="x86_64">
		<type image="iso" publisher="Fedora Project" kernelcmdline="quiet rhgb" erofscompression="lzma,level=6"/>
	</preferences>
	<preferences profiles="LiveInstall" arch="aarch64">
		<type image="iso" publisher="Fedora Project" kernelcmdline="quiet rhgb" erofscompression="lzma,level=6"/>
	</preferences>
</image>
'''


class ImageTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        d = self.desc = self.tmp / "desc"
        (d / "components").mkdir(parents=True)
        (d / "root" / "etc").mkdir(parents=True)
        (d / "Fedora.kiwi").write_text('<image schemaversion="7.4" name="Fedora">\n'
                                       '\t<packages type="bootstrap">\n\t</packages>\n</image>\n')
        (d / "components" / "liveinstall.xml").write_text(LIVE)
        (d / "config.sh").write_text("#!/bin/bash\necho hi\n\nexit 0\n")
        self.stage = self.tmp / "stage"
        (self.stage / "usr" / "bin").mkdir(parents=True)
        (self.stage / "usr" / "bin" / "lexe").write_text("")

    def tearDown(self):
        # The overlay copies the build host's directory modes (/usr/bin is 0555
        # on Fedora); without root, nothing inside those could be removed.
        for d, _, _ in os.walk(self.tmp):
            os.chmod(d, 0o755)
        shutil.rmtree(self.tmp)

    def test_image_packages_make_the_profile_plan_empty(self):
        p = load_profile(REPO / "manifests", "desktop")
        pkgs = set(image.packages())
        self.assertLessEqual(p.install, pkgs)
        self.assertTrue({"bubblewrap", "libsodium", "python3"} <= pkgs)
        self.assertNotIn("powertop", pkgs, "hardware conditionals belong to the real machine")
        self.assertEqual(image.packages(), sorted(pkgs), "deterministic order")

    def test_every_edition_image_holds_its_profile(self):
        """ADR 0013: each edition's image carries its profile's packages and
        those of its enabled features, so its first plan is empty."""
        for e in image.EDITIONS:
            p = load_profile(REPO / "manifests", e)
            pkgs = set(image.packages(profile_id=e))
            self.assertLessEqual(p.install - p.remove, pkgs, e)
            self.assertLessEqual(p.features, set(image.image_features(p)), e)
        self.assertNotIn("qemu-kvm", image.packages(profile_id="minima"), "Minima has no USHA VM")

    def test_remix_replaces_fedora_branding(self):
        xml = image.profile_xml()
        self.assertIn('<package name="generic-logos"/>', xml)
        self.assertNotIn("<ignore", xml, "KIWI 11.1.31 + dnf5 fail with excludes")
        self.assertNotIn('<package name="fedora-logos"/>', xml)

    def test_bundled_repository_trusts_only_the_pinned_keys(self):
        # ADR 0019 bundles Brave Origin: the image installs it from Brave's
        # repository, verified with exactly the keys the feature pins.
        profile = load_profile(image.REPO / "manifests", "desktop")
        pinned = next(f.content for c in profile.conditionals if c.capability == "feature.brave"
                      for f in c.files if f.path.endswith(".asc"))
        with tempfile.TemporaryDirectory() as d:
            xml = image.profile_xml(keydir=Path(d))
            keys = sorted(Path(d).glob("brave-browser-*.asc"))
            self.assertEqual(len(keys), 3)
            self.assertEqual("".join(k.read_text() for k in keys).split(), pinned.split())
            self.assertIn('package_gpgcheck="true"', xml)
            self.assertEqual(xml.count("<signing key="), 3)
            self.assertIn('<package name="brave-origin"/>', xml)
        self.assertNotIn("<repository", image.profile_xml(), "no keys, no repository")

    def test_layer_uses_fedoras_profile_name(self):
        # upstream config.sh sets up the KDE live session by matching "KDE" in
        # the profile name; a new name silently skipped it (no desktop).
        xml = image.profile_xml()
        self.assertIn('profiles="KDE-Desktop-Live"', xml)
        self.assertNotIn("<profile ", xml)

    def test_lock_pins_full_commits(self):
        lock = image.lock()
        for k in ("kiwi_descriptions", "lexe"):
            self.assertRegex(lock[k]["commit"], r"^[0-9a-f]{40}$")

    def test_assemble_layers_on_upstream(self):
        image.assemble(self.desc, self.stage)
        top = (self.desc / "UshaOS.kiwi").read_text()
        self.assertIn('name="UshaOS"', top)
        self.assertIn("this://./ushaos/ushaos.xml", top)
        live = (self.desc / "components" / "liveinstall.xml").read_text()
        self.assertEqual(live.count("console=ttyS0"), 1, "serial console on x86_64 only")
        self.assertNotIn("Fedora Project", live)
        if image.EROFS_COMPRESSION:  # every live type, not only the first
            self.assertNotIn("lzma,level=6", live)
            self.assertEqual(live.count(image.EROFS_COMPRESSION), 2)
        cfg = (self.desc / "config.sh").read_text()
        self.assertTrue(cfg.endswith("fi\n\nexit 0\n"))
        self.assertIn("/usr/libexec/ushaos/image-config.sh", cfg)
        root = self.desc / "root"
        for f in ("usr/bin/ushaos", "usr/bin/lexe", "usr/lib/ushaos/ushaos/cli.py",
                  "usr/lib/ushaos/manifests/profiles/desktop.toml",
                  "usr/lib/systemd/system/ushaos-healthcheck.service",
                  "usr/lib/systemd/system-preset/80-ushaos.preset",
                  "usr/lib/systemd/user-preset/80-ushaos.preset", "etc"):
            self.assertTrue((root / f).exists(), f)
        self.assertFalse(list(root.rglob("__pycache__")))

    def test_hook_carries_source_date_epoch(self):
        # KIWI runs config.sh without the build environment, so the epoch
        # must be written into the hook for the in-chroot apply to see it.
        from unittest import mock
        with mock.patch.dict("os.environ", {"SOURCE_DATE_EPOCH": "1766500000"}):
            image.assemble(self.desc, self.stage)
        cfg = (self.desc / "config.sh").read_text()
        self.assertIn("SOURCE_DATE_EPOCH=1766500000 /usr/libexec/ushaos/image-config.sh", cfg)

    def test_assemble_fails_loudly_when_upstream_changes(self):
        (self.desc / "config.sh").write_text("#!/bin/bash\necho hi\n")
        with self.assertRaises(SystemExit):
            image.assemble(self.desc, self.stage)



class OverlayLauncherTests(unittest.TestCase):
    OVERLAY = REPO / "image" / "overlay"

    def test_overlay_launchers_point_at_shipped_programs(self):
        apps = sorted([*(self.OVERLAY / "usr" / "share" / "applications").glob("*.desktop"),
                       *(self.OVERLAY / "etc" / "xdg" / "autostart").glob("*.desktop")])
        self.assertTrue(apps)
        for app in apps:
            exec_ = next(l for l in app.read_text(encoding="utf-8").splitlines()
                         if l.startswith("Exec="))[5:].split()[0]
            target = (self.OVERLAY / exec_.lstrip("/") if exec_.startswith("/")
                      else self.OVERLAY / "usr" / "bin" / exec_)
            self.assertTrue(target.is_file(), app.name)

    def test_usha_key_shortcut_names_a_shipped_launcher(self):
        config = (self.OVERLAY / "usr" / "libexec" / "ushaos" / "image-config.sh").read_text(encoding="utf-8")
        self.assertIn('"Meta+A, I"', config)
        # kglobalaccel ignores an /etc/xdg-only entry: new users must carry it.
        self.assertIn("/etc/skel/.config/kglobalshortcutsrc", config)
        self.assertIn("--group ushaos-ai.desktop", config)
        # Usha+Tab opens the Overview, and the activity switcher gives it up.
        self.assertIn("Overview=Meta+W\\tMeta+Tab,Meta+W,Toggle Overview", config)
        self.assertIn("next activity=none,Meta+Tab,", config)
        self.assertIn("[services][org.kde.plasma-systemmonitor.desktop]\\n_launch=Ctrl+Esc\\tCtrl+Shift+Esc", config)
        self.assertTrue((self.OVERLAY / "usr" / "share" / "applications" / "ushaos-ai.desktop").is_file())


    def test_polkit_actions_name_shipped_executables(self):
        import re
        actions = sorted((self.OVERLAY / "usr" / "share" / "polkit-1" / "actions").glob("*.policy"))
        self.assertTrue(actions)
        for action in actions:
            for path in re.findall(r'exec\.path">([^<]+)<', action.read_text(encoding="utf-8")):
                self.assertTrue((self.OVERLAY / path.lstrip("/")).is_file(), f"{action.name}: {path}")


class RootfsManifestTests(unittest.TestCase):
    """Reproducibility triage depends on the diff putting each difference
    in the right category: a mislabelled mtime-only change would hide a
    content change, and the reverse would send the investigation astray."""

    def _tree(self, base: Path, files: dict, mtime: int) -> Path:
        for rel, data in files.items():
            f = base / rel
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_bytes(data)
            os.utime(f, (mtime, mtime))
        for d in [base, *(p for p in base.rglob("*") if p.is_dir())]:
            os.utime(d, (mtime, mtime))  # creation time would differ between trees
        return base

    def test_differences_are_classified(self):
        with tempfile.TemporaryDirectory() as td:
            td = Path(td)
            common = {"usr/a": b"same", "usr/b": b"same", "etc/c": b"old"}
            a = self._tree(td / "a", {**common, "var/only-a": b"x"}, 1000)
            b = self._tree(td / "b", {**common, "etc/c": b"new", "var/only-b": b"y"}, 1000)
            os.utime(b / "usr/b", (2000, 2000))  # same bytes, later mtime
            image.rootfs_manifest(a, td / "a.tsv.gz")
            image.rootfs_manifest(b, td / "b.tsv.gz")
            d = image.rootfs_diff(td / "a.tsv.gz", td / "b.tsv.gz")
            self.assertEqual(d["only_a"], ["var/only-a"])
            self.assertEqual(d["only_b"], ["var/only-b"])
            self.assertEqual(d["content"], ["etc/c"])
            self.assertEqual(d["mtime_only"], ["usr/b"])
            self.assertEqual(image.rootfs_diff(td / "a.tsv.gz", td / "a.tsv.gz"),
                             {"only_a": [], "only_b": [], "content": [], "mode": [], "mtime_only": []})


if __name__ == "__main__":
    unittest.main()


@unittest.skipIf(os.name == "nt", "POSIX directory modes")
class OverlayModeTests(unittest.TestCase):
    def test_overlay_directories_take_the_host_mode(self):
        with tempfile.TemporaryDirectory() as d:
            host, overlay = Path(d) / "host", Path(d) / "overlay"
            (host / "usr" / "bin").mkdir(parents=True)
            (host / "usr" / "bin").chmod(0o555)
            (overlay / "usr" / "bin").mkdir(parents=True)
            (overlay / "usr" / "share" / "ushaos").mkdir(parents=True)
            changed = image.match_dir_modes(overlay, host)
            self.assertEqual(changed, ["usr/bin 555"])
            self.assertEqual(stat.S_IMODE((overlay / "usr" / "bin").stat().st_mode), 0o555)
            self.assertEqual(image.match_dir_modes(overlay, host), [], "idempotent")
            (host / "usr" / "bin").chmod(0o755)  # let the temp dir be removed


class StartLabelTests(unittest.TestCase):
    def test_start_label_autostart(self):
        overlay = Path(__file__).resolve().parent.parent / "image" / "overlay"
        script = (overlay / "usr/libexec/ushaos/start-label").read_text(encoding="utf-8")
        self.assertIn('writeConfig("menuLabel", "Start")', script)
        self.assertIn("org.kde.plasma.kickoff", script)
        self.assertIn("start-label-done", script, "once per user: a later rename is kept")
        entry = (overlay / "etc/xdg/autostart/ushaos-start-label.desktop").read_text(encoding="utf-8")
        self.assertIn("Exec=/usr/libexec/ushaos/start-label", entry)
        self.assertIn('"usr/libexec/ushaos/start-label"', (overlay.parent.parent / "tools/image.py").read_text(encoding="utf-8"))


@unittest.skipIf(os.name != "posix" or not shutil.which("sh"), "runs the Setup shell script")
class SetupDialogTests(unittest.TestCase):
    """UshaOS Setup with kdialog, pkexec and ushaos stubbed: what it asks the
    privileged ushaos to do for each choice."""

    STUBS = {
        "kdialog": '''#!/bin/sh
echo "kdialog $*" >>"$LOG"
case "$*" in *--menu*) echo apps ;; *--checklist*) printf '%s\\n' $CHOSEN ;;
*--yesno*) [ "$KEEP" = yes ] ;; esac''',
        "pkexec": '''#!/bin/sh
echo "pkexec $*" >>"$LOG"
case "$*" in *" apply "*) echo "applied; transaction T1" ;; *" confirm T1"*) echo "kept T1" ;; esac''',
        "ushaos": '''#!/bin/sh
printf 'vm on\\nbrave off\\n\'''',
    }

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)
        for name, body in self.STUBS.items():
            p = self.tmp / name
            p.write_text(body + "\n", encoding="utf-8")
            p.chmod(0o755)

    def run_setup(self, edition, chosen, keep="yes", args=(), **env_extra):
        import subprocess
        ed = self.tmp / "image-edition"
        ed.write_text(f"profile={edition}\n", encoding="utf-8")
        log = self.tmp / "log"
        log.write_text("", encoding="utf-8")
        env = dict(os.environ, PATH=f"{self.tmp}:{os.environ['PATH']}", LOG=str(log),
                   CHOSEN=chosen, KEEP=keep, USHAOS_EDITION_FILE=str(ed), **env_extra)
        subprocess.run(["sh", str(REPO / "image/overlay/usr/bin/ushaos-setup"), *args], env=env, check=True)
        return [line.removeprefix("pkexec ") for line in log.read_text().splitlines()
                if line.startswith("pkexec ")]

    def test_unticking_removes_only_that_feature_never_a_revert(self):
        self.assertEqual(self.run_setup("desktop", ""), ["/usr/bin/ushaos --wait 3600 apply --disable vm --yes"])
        self.assertEqual(self.run_setup("server", "brave"),
                         ["/usr/bin/ushaos --wait 3600 apply --enable brave --disable vm --confirm 5 --yes",
                          "/usr/bin/ushaos --wait 3600 confirm T1"])

    def test_first_run_waits_for_a_real_user_session(self):
        defs = self.tmp / "login.defs"
        cfg = self.tmp / "cfg"
        for uid_min, expect_dialogs in ((os.getuid() + 1, False), (0, True)):
            shutil.rmtree(cfg, ignore_errors=True)
            defs.write_text(f"UID_MIN {uid_min}\n", encoding="utf-8")
            self.run_setup("desktop", "vm", args=["--first-run"], USHAOS_LOGIN_DEFS=str(defs),
                           XDG_CONFIG_HOME=str(cfg))
            self.assertEqual("kdialog" in (self.tmp / "log").read_text(), expect_dialogs, uid_min)
            # The first-time-setup account must not use up the person's first run.
            self.assertEqual((cfg / "ushaos" / "setup-done").exists(), expect_dialogs)

    def test_server_changes_are_kept_only_when_confirmed(self):
        self.assertEqual(self.run_setup("network", "vm brave", keep="yes"),
                         ["/usr/bin/ushaos --wait 3600 apply --enable brave --confirm 5 --yes",
                          "/usr/bin/ushaos --wait 3600 confirm T1"])
        self.assertEqual(self.run_setup("absolute", "vm brave", keep="no"),
                         ["/usr/bin/ushaos --wait 3600 apply --enable brave --confirm 5 --yes",
                          "/usr/bin/ushaos --wait 3600 rollback T1 --if-unconfirmed --yes"])

    def test_desktop_changes_apply_without_a_confirm_window(self):
        self.assertEqual(self.run_setup("desktop", "vm brave"),
                         ["/usr/bin/ushaos --wait 3600 apply --enable brave --yes"])


@unittest.skipIf(os.name == "nt", "POSIX shell script")
class RescueImageTests(unittest.TestCase):
    """ADR 0017: the install skips the rescue initramfs; a timer builds it once later."""
    OVERLAY = REPO / "image" / "overlay"

    def test_deferred_build_overrides_the_install_time_no_and_cleans_up(self):
        import subprocess
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            confdir, mid = d / "conf.d", d / "machine-id"
            mid.write_text("abc123\n")
            plugin = d / "plugin"
            # The plugin sources every conf file in name order (51-dracut-rescue.install):
            # record what it would decide, and its arguments.
            plugin.write_text(
                "#!/bin/sh\n"
                f"for f in '{self.OVERLAY}'/etc/dracut.conf.d/*.conf '{confdir}'/*.conf; do"
                ' printf "%s\\t%s\\n" "${f##*/}" "$f"; done | sort | cut -f2 |'
                ' { while IFS= read -r f; do . "$f"; done\n'
                f"  echo \"$dracut_rescue_image $*\" > '{d}/ran'; }}\n")
            plugin.chmod(0o755)
            env = dict(os.environ, USHAOS_RESCUE_PLUGIN=str(plugin), USHAOS_RESCUE_CONFDIR=str(confdir),
                       USHAOS_MACHINE_ID_FILE=str(mid))
            subprocess.run(["sh", str(self.OVERLAY / "usr/libexec/ushaos/rescue-image")], env=env, check=True,
                           capture_output=True)
            kver = os.uname().release
            self.assertEqual((d / "ran").read_text().split(),
                             ["yes", "add", kver, f"/boot/abc123/{kver}", f"/lib/modules/{kver}/vmlinuz"])
            self.assertEqual(list(confdir.iterdir()), [], "the temporary yes is removed")

    def test_install_defers_and_the_timer_is_enabled(self):
        conf = (self.OVERLAY / "etc/dracut.conf.d/90-ushaos-rescue-deferred.conf").read_text()
        self.assertIn('dracut_rescue_image="no"', conf)
        self.assertIn("enable ushaos-rescue-image.timer",
                      (self.OVERLAY / "usr/lib/systemd/system-preset/80-ushaos.preset").read_text())
        unit = (self.OVERLAY / "usr/lib/systemd/system/ushaos-rescue-image.service").read_text()
        self.assertIn("ExecStart=/usr/libexec/ushaos/rescue-image", unit)
