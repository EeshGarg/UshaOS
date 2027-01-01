import json
import os
import shutil
import tempfile
import unittest
from unittest import mock
from pathlib import Path

from ushaos import apply as tx
from ushaos import kconfig
from ushaos import plan as planner
from ushaos.hardware import capabilities
from ushaos.manifest import ManifestError, load_profile
from ushaos.probe import FixtureProbe

REPO = Path(__file__).resolve().parent.parent
MANIFESTS = REPO / "manifests"
FIXTURE = REPO / "tests" / "fixtures" / "fedora-kde-41"


class Sandbox(unittest.TestCase):
    """Each test works on a disposable copy of the fixture."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        shutil.copytree(FIXTURE, self.tmp / "fx")
        self.state = self.tmp / "fx" / "state.json"
        self.root = self.tmp / "fx" / "root"

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def probe(self):
        return FixtureProbe(self.state, self.root)

    def plan(self, profile="desktop", manifests=MANIFESTS):
        return planner.build(load_profile(manifests, profile), self.probe())

    def apply(self, p=None):
        probe = self.probe()
        p = p or planner.build(load_profile(MANIFESTS, "desktop"), probe)
        return tx.apply(p, probe, tx.FixtureBackend(probe, self.state))

    def write_manifest(self, pid, body):
        d = self.tmp / "m" / "profiles"
        d.mkdir(parents=True, exist_ok=True)
        (d / f"{pid}.toml").write_text(f'schema = 1\nid = "{pid}"\n' + body, encoding="utf-8")
        return self.tmp / "m"


class ManifestTests(Sandbox):
    def test_layering_merges_base_into_desktop(self):
        p = load_profile(MANIFESTS, "desktop")
        self.assertEqual(p.layers, ["base", "desktop"])
        self.assertIn("fwupd", p.install)
        self.assertIn("kate", p.install)

    def test_child_can_reverse_parent(self):
        self.write_manifest("a", '[packages]\ninstall = ["x"]\n')
        m = self.write_manifest("b", 'extends = ["a"]\n[packages]\nremove = ["x"]\n')
        p = load_profile(m, "b")
        self.assertEqual((p.install, p.remove), (set(), {"x"}))

    def test_cycle_rejected(self):
        self.write_manifest("a", 'extends = ["b"]\n')
        m = self.write_manifest("b", 'extends = ["a"]\n')
        with self.assertRaisesRegex(ManifestError, "cycle"):
            load_profile(m, "a")

    def test_option_like_package_names_rejected(self):
        for bad in ("-y", "--setopt=x", "a b", "pkg;rm"):
            m = self.write_manifest("a", f'[packages]\ninstall = ["{bad}"]\n')
            with self.assertRaisesRegex(ManifestError, "invalid package"):
                load_profile(m, "a")
        m = self.write_manifest("b", '[[conditional]]\nif = "x"\ninstall = ["--nogpgcheck"]\n')
        with self.assertRaisesRegex(ManifestError, "invalid package"):
            load_profile(m, "b")

    def test_dnf_backend_never_passes_double_dash(self):
        calls = []
        b = tx.DnfBackend()
        b._run = lambda tool, args: calls.append([tool, *args])
        b.install(["kate"]); b.remove(["ark"])
        self.assertEqual(calls, [["dnf", "install", "-y", "kate"], ["dnf", "remove", "-y", "ark"]])

    def test_backend_routes_flatpaks_and_orders_them_around_dnf(self):
        calls = []
        b = tx.DnfBackend()
        b._run = lambda tool, args: calls.append([tool, *args])
        b.install(["flatpak:org.example.App", "flatpak"])
        b.remove(["flatpak", "flatpak:org.example.App", "flatpak:org.example.Platform/x86_64/1"])
        self.assertEqual(calls, [
            ["dnf", "install", "-y", "flatpak"],  # flatpak itself first
            ["flatpak", "install", "--system", "--noninteractive", "-y", "flathub", "org.example.App"],
            ["flatpak", "uninstall", "--system", "--noninteractive", "-y",
             "org.example.App", "org.example.Platform/x86_64/1"],  # before flatpak goes
            ["dnf", "remove", "-y", "flatpak"]])

    def test_signing_keys_are_removed_with_rpm_not_dnf(self):
        calls = []
        b = tx.DnfBackend()
        def run(tool, args):
            calls.append([tool, *args])
            if tool == "rpm":
                raise tx.ApplyError("rpm refuses")  # newer rpm: keys via rpmkeys
        b._run = run
        b.remove(["brave-origin", "gpg-pubkey-47d32a74e9a9e013-67d85d73"])
        self.assertEqual(calls, [["dnf", "remove", "-y", "brave-origin"],
                                 ["rpm", "-e", "gpg-pubkey-47d32a74e9a9e013-67d85d73"],
                                 ["rpmkeys", "--delete", "47d32a74e9a9e013"]])

    def test_flatpak_ids_are_validated(self):
        m = self.write_manifest("f", '[[conditional]]\nif = "x"\nflatpak = ["--user"]\n')
        with self.assertRaisesRegex(ManifestError, "not a Flatpak application ID"):
            load_profile(m, "f")

    def test_unknown_key_and_relative_path_rejected(self):
        m = self.write_manifest("a", 'pakages = {}\n')
        with self.assertRaisesRegex(ManifestError, "unknown keys"):
            load_profile(m, "a")
        m = self.write_manifest("b", '[[files]]\npath = "etc/x"\ncontent = ""\n')
        with self.assertRaisesRegex(ManifestError, "absolute"):
            load_profile(m, "b")

    def test_unsafe_or_unconvergent_declarations_rejected(self):
        kde = '[[kde]]\nfile = "{f}"\ngroup = "G"\nkey = "{k}"\nvalue = "{v}"\n'
        cases = {
            "reserved": '[[files]]\npath = "/var/lib/ushaos/state.json"\ncontent = ""\n',
            "inside another": '[[files]]\npath = "/etc/a"\ncontent = ""\n'
                              '[[files]]\npath = "/etc/a/b"\ncontent = ""\n',
            "normalized": '[[files]]\npath = "/etc/./x"\ncontent = ""\n',
            "octal": '[[files]]\npath = "/etc/x"\ncontent = ""\nmode = "0999"\n',
            "bare KDE": kde.format(f="..", k="k", v="v"),
            "invalid KConfig value": kde.format(f="kdeglobals", k="k", v="v "),
            "invalid KConfig key": kde.format(f="kdeglobals", k="a=b", v="v"),
            "expected a table": 'packages = ["kate"]\n',
            "invalid TOML": 'packages = = 1\n',
            "non-negative integer": '[target]\nmin_version = "41"\n',
        }
        for i, (message, body) in enumerate(cases.items()):
            m = self.write_manifest(f"c{i}", body)
            with self.subTest(message), self.assertRaisesRegex(ManifestError, message):
                load_profile(m, f"c{i}")

    def test_kde_booleans_use_kconfig_spelling(self):
        m = self.write_manifest("a", '[[kde]]\nfile = "kdeglobals"\ngroup = "KDE"\n'
                                     'key = "SingleClick"\nvalue = false\n')
        [s] = load_profile(m, "a").kde.values()
        self.assertEqual(s.value, "false")


class HardwareTests(unittest.TestCase):
    def test_desktop_amd_nvidia(self):
        caps = capabilities({
            "cpuinfo": "vendor_id : AuthenticAMD\nflags : svm\n",
            "lspci": "01:00.0 VGA compatible controller [0300]: NVIDIA [10de:2684]\n"
                     "0c:00.0 Display controller [0380]: AMD [1002:164e]\n"
                     "00:14.0 USB controller [0c03]: Intel [8086:7ae0]\n",
            "chassis_type": "3", "power_supplies": [], "virt": "none",
        })
        self.assertEqual(caps, ["cpu.vendor.amd", "cpu.virtualization", "gpu.amd", "gpu.nvidia"])

    def test_npu_discovery_from_the_accelerator_class(self):
        caps = capabilities({"lspci": "00:0b.0 Processing accelerators [1200]: Intel [8086:7d1d]\n"
                                      "c4:00.1 Signal processing controller [1180]: AMD [1022:17f0]\n"})
        self.assertEqual(caps, ["npu.intel", "npu.present"])
        caps = capabilities({"lspci": "c5:00.1 Processing accelerators [1200]: AMD [1022:1502]\n"
                                      "01:00.0 Processing accelerators [1200]: Other [1e2d:0001]\n"})
        self.assertEqual(caps, ["npu.amd", "npu.present"])

    def test_x86_64_levels_are_cumulative(self):
        from ushaos.hardware import X86_LEVELS
        v2, v3, v4 = (need for _, need in X86_LEVELS)
        def levels(flags):
            caps = capabilities({"cpuinfo": "flags : " + " ".join(sorted(flags)) + "\n"})
            return [c for c in caps if c.startswith("cpu.level.")]
        self.assertEqual(levels({"lm"}), [])
        self.assertEqual(levels({"lm"} | v2 | v3), ["cpu.level.x86-64-v2", "cpu.level.x86-64-v3"])
        self.assertEqual(levels({"lm"} | v2 | v3 | v4)[-1], "cpu.level.x86-64-v4")
        self.assertEqual(levels({"lm"} | v2 | (v3 - {"abm"}) | v4), ["cpu.level.x86-64-v2"])
        self.assertEqual(levels(v2 | v3), [], "32-bit CPUs have no x86-64 level")

    def test_empty_input(self):
        self.assertEqual(capabilities({}), [])


class LiveProbePackageTests(unittest.TestCase):
    def test_foreign_arch_copies_and_signing_keys_are_their_own_packages(self):
        # A multilib copy added beside a native package must appear in the
        # before/after delta, or rollback would leave it installed.
        from ushaos import probe
        rpm = ("glibc x86_64 2.44-3\nglibc i686 2.44-3\nbash x86_64 5.3-1\ntzdata noarch 2026a-1\n"
               "gpg-pubkey (none) 31645531-66b6dccf\ngpg-pubkey (none) 20038257-63ab09c9\n")
        out = {"rpm": rpm, "flatpak": ""}
        with mock.patch.object(probe, "_run", side_effect=lambda cmd: out[cmd[0]]), \
             mock.patch.object(probe.platform, "machine", return_value="x86_64"):
            self.assertEqual(probe.LiveProbe().installed_packages(),
                             {"glibc", "glibc.i686", "bash", "tzdata", "gpg-pubkey",
                              "gpg-pubkey-31645531-66b6dccf", "gpg-pubkey-20038257-63ab09c9"})

    def test_system_flatpak_apps_and_runtimes_join_the_package_set(self):
        from ushaos import probe
        def run(cmd):
            if cmd[0] == "rpm":
                return "flatpak x86_64 1.16-1\n"
            return "org.example.App\n" if "--app" in cmd else "org.example.Platform/x86_64/24.08\n"
        with mock.patch.object(probe, "_run", side_effect=run), \
             mock.patch.object(probe.platform, "machine", return_value="x86_64"):
            self.assertEqual(probe.LiveProbe().installed_packages(),
                             {"flatpak", "flatpak:org.example.App", "flatpak:org.example.Platform/x86_64/24.08"})


class KConfigTests(unittest.TestCase):
    def test_set_preserves_and_is_idempotent(self):
        src = "# c\n[General]\nfont=x\n\n[KDE]\nAnim=1\n"
        once = kconfig.set_value(src, "KDE", "SingleClick", "false")
        self.assertEqual(kconfig.set_value(once, "KDE", "SingleClick", "false"), once)
        self.assertIn("# c\n[General]\nfont=x\n", once)
        self.assertEqual(kconfig.get(once, "KDE", "SingleClick"), "false")
        self.assertIsNone(kconfig.get(once, "General", "SingleClick"))

    def test_nested_group_and_replace(self):
        t = kconfig.set_value("", "A/B", "k", "1")
        self.assertEqual(t, "[A][B]\nk=1\n")
        self.assertEqual(kconfig.set_value(t, "A/B", "k", "2"), "[A][B]\nk=2\n")


def installs(plan) -> list[str]:
    return [p for a in plan.actions if a["op"] == "install" for p in a["packages"]]


class PlanApplyTests(Sandbox):
    def test_plan_is_deterministic(self):
        self.assertEqual(self.plan().to_dict(), self.plan().to_dict())

    def test_conditional_follows_hardware(self):
        self.assertIn("powertop", installs(self.plan()))
        data = json.loads(self.state.read_text())
        data["hardware"] = {"chassis_type": "3"}
        self.state.write_text(json.dumps(data))
        self.assertNotIn("powertop", installs(self.plan()))

    def test_apply_then_idempotent_then_rollback(self):
        before_pkgs = self.probe().installed_packages()
        before_kde = (self.root / "etc/xdg/kdeglobals").read_bytes()
        t = self.apply()
        self.assertEqual(self.plan().actions, [], "second plan must be empty")
        self.assertIn("SingleClick=false", (self.root / "etc/xdg/kdeglobals").read_text())

        tx.rollback(t, self.probe(), tx.FixtureBackend(self.probe(), self.state))
        self.assertEqual(self.probe().installed_packages(), before_pkgs)
        self.assertEqual((self.root / "etc/xdg/kdeglobals").read_bytes(), before_kde)
        self.assertFalse((self.root / "etc/ushaos/release").exists())
        self.assertFalse((self.root / planner.STATE_PATH.lstrip("/")).exists())
        with self.assertRaises(tx.ApplyError):
            tx.rollback(t, self.probe(), tx.FixtureBackend(self.probe(), self.state))

    def test_repository_files_come_before_packages_and_roll_back(self):
        # A conditional repository (Brave Origin) is written, with its pinned
        # key, before dnf runs; rollback removes the package and both files.
        before_pkgs = self.probe().installed_packages()
        probe = self.probe()
        p = planner.build(load_profile(MANIFESTS, "desktop"), probe, {"brave"})
        ops = [(a["op"], a.get("path")) for a in p.actions]
        first_pkg = next(i for i, (op, _) in enumerate(ops) if op in ("install", "remove"))
        self.assertLess(ops.index(("file", "/etc/pki/rpm-gpg/ushaos-brave-origin.asc")), first_pkg)
        self.assertLess(ops.index(("file", "/etc/yum.repos.d/brave-browser.repo")), first_pkg)
        self.assertIn("brave-origin", installs(p))
        # A default since ADR 0019, and the user can still turn it off.
        self.assertIn("brave-origin", installs(self.plan()))
        off = planner.build(load_profile(MANIFESTS, "desktop"), self.probe(), disable={"brave"})
        self.assertNotIn("brave-origin", str(off.actions))
        t = tx.apply(p, probe, tx.FixtureBackend(probe, self.state))
        self.assertEqual(self.plan().actions, [], "brave stays enabled: re-plan empty")
        tx.rollback(t, self.probe(), tx.FixtureBackend(self.probe(), self.state))
        self.assertEqual(self.probe().installed_packages(), before_pkgs)
        self.assertFalse((self.root / "etc/yum.repos.d/brave-browser.repo").exists())
        self.assertFalse((self.root / "etc/pki/rpm-gpg/ushaos-brave-origin.asc").exists())

    def test_flathub_app_remote_first_then_app_and_rolls_back(self):
        before_pkgs = self.probe().installed_packages()
        probe = self.probe()
        p = planner.build(load_profile(MANIFESTS, "desktop"), probe, {"onlyoffice", "vscodium"})
        self.assertEqual(p.errors, [], "the shared remote file is declared identically")
        self.assertEqual((p.actions[0]["op"], p.actions[0]["path"]),
                         ("file", "/etc/flatpak/remotes.d/flathub.flatpakrepo"))
        installs = next(a for a in p.actions if a["op"] == "install")["packages"]
        self.assertIn("flatpak:org.onlyoffice.desktopeditors", installs)
        self.assertIn("flatpak:com.vscodium.codium", installs)
        t = tx.apply(p, probe, tx.FixtureBackend(probe, self.state))
        self.assertEqual(self.plan().actions, [])
        tx.rollback(t, self.probe(), tx.FixtureBackend(self.probe(), self.state))
        self.assertEqual(self.probe().installed_packages(), before_pkgs)
        self.assertFalse((self.root / "etc/flatpak/remotes.d/flathub.flatpakrepo").exists())

    def test_rollback_removes_flatpak_runtimes_before_the_flatpak_rpm(self):
        runtime = "flatpak:org.freedesktop.Platform/x86_64/24.08"

        class Backend(tx.FixtureBackend):  # like flatpak: an app brings its runtime
            removals = []
            def install(self, pkgs):
                super().install(list(pkgs) + ([runtime] if any(p.startswith("flatpak:") for p in pkgs) else []))
            def remove(self, pkgs):
                Backend.removals.append(sorted(pkgs))
                super().remove(pkgs)

        data = json.loads(self.state.read_text())  # a minimal system: no flatpak RPM yet
        data["packages"] = [x for x in data["packages"] if x != "flatpak"]
        self.state.write_text(json.dumps(data))
        before_pkgs = self.probe().installed_packages()
        probe = self.probe()
        p = planner.build(load_profile(MANIFESTS, "desktop"), probe, {"vscodium"})
        self.assertIn("flatpak", next(a for a in p.actions if a["op"] == "install")["packages"])
        t = tx.apply(p, probe, Backend(probe, self.state))
        tx.rollback(t, self.probe(), Backend(self.probe(), self.state))
        first = Backend.removals[0]
        self.assertIn("flatpak", first)
        self.assertIn(runtime, first, "runtime must leave in the same call as the flatpak RPM")
        self.assertEqual(self.probe().installed_packages(), before_pkgs)

    def test_failed_apply_is_journaled_and_rollbackable(self):
        probe = self.probe()
        p = planner.build(load_profile(MANIFESTS, "desktop"), probe)
        p.actions.append({"op": "bogus"})
        with self.assertRaises(tx.ApplyError):
            tx.apply(p, probe, tx.FixtureBackend(probe, self.state))
        [t] = tx.list_transactions(self.probe())
        self.assertEqual(json.loads((t / "journal.json").read_text())["status"], "failed")
        tx.rollback(t, self.probe(), tx.FixtureBackend(self.probe(), self.state))
        self.assertFalse((self.root / "etc/ushaos/release").exists())

    def test_incompatible_systems_refused(self):
        data = json.loads(self.state.read_text())
        data["os_release"] = "ID=fedora\nVARIANT_ID=workstation\nVERSION_ID=41\n"
        data["ostree"] = True
        self.state.write_text(json.dumps(data))
        p = self.plan()
        self.assertEqual(len(p.errors), 2)
        with self.assertRaises(tx.ApplyError):
            self.apply(p)

    def test_release_upgrade_keeps_the_system_converged(self):
        """After `dnf system-upgrade` (here 41 -> 45) the applied profile still
        plans empty: no reinstall, no file churn, nothing removed."""
        self.apply()
        data = json.loads(self.state.read_text())
        data["os_release"] = data["os_release"].replace("VERSION_ID=41", "VERSION_ID=45")
        self.assertIn("VERSION_ID=45", data["os_release"])
        self.state.write_text(json.dumps(data))
        p = self.plan()
        self.assertEqual((p.errors, p.actions, p.released), ([], [], []))

    def test_release_below_profile_minimum_is_refused(self):
        data = json.loads(self.state.read_text())
        data["os_release"] = data["os_release"].replace("VERSION_ID=41", "VERSION_ID=40")
        self.state.write_text(json.dumps(data))
        self.assertTrue(any("40" in e for e in self.plan().errors))

    def test_planning_scales_to_a_real_package_count(self):
        """A Fedora KDE install has about 3000 RPMs. Planning stays well under
        a second (generous bound: a 5x regression on a slow CI runner fails)."""
        import time
        data = json.loads(self.state.read_text())
        data["packages"] = sorted(set(data["packages"]) | {f"pkg-{i:04d}" for i in range(3000)})
        self.state.write_text(json.dumps(data))
        profile = load_profile(MANIFESTS, "desktop")
        t0 = time.perf_counter()
        for _ in range(10):
            planner.build(profile, self.probe())
        per_plan = (time.perf_counter() - t0) / 10
        self.assertLess(per_plan, 0.5, f"{per_plan:.3f}s per plan")

    def test_upgrade_reports_released_packages(self):
        self.apply()
        m = self.write_manifest("desktop", '[target]\nmin_version = 41\n[packages]\ninstall = ["kate"]\n')
        p = self.plan(manifests=m)
        self.assertIn("fastfetch", p.released)
        self.assertNotIn("kate", p.released)
        self.assertFalse(any(a["op"] == "remove" for a in p.actions), "released packages are never removed")



class SourceDateEpochTests(Sandbox):
    """Image builds pin transaction timestamps; a pinned clock must never make
    two transactions share (and overwrite) one journal."""

    def test_pinned_epoch_names_the_transaction_deterministically(self):
        with mock.patch.dict("os.environ", {"SOURCE_DATE_EPOCH": "1766500000"}):
            t = self.apply()
        self.assertTrue(t.name.startswith("20251223T142640000000Z-"), t.name)

    def test_colliding_transaction_is_refused_untouched(self):
        with mock.patch.dict("os.environ", {"SOURCE_DATE_EPOCH": "1766500000"}):
            first = self.apply()
            tx.rollback(first, self.probe(), tx.FixtureBackend(self.probe(), self.state))
            journal = (first / "journal.json").read_bytes()
            with self.assertRaises(tx.ApplyError):
                self.apply()
        self.assertEqual((first / "journal.json").read_bytes(), journal)


class ReplaceTests(unittest.TestCase):
    """A transient Windows lock on the target is retried; elsewhere it is an error."""

    def flaky(self, failures):
        calls = []
        real = os.replace

        def fake(src, dst):
            calls.append(1)
            if len(calls) <= failures:
                raise PermissionError(13, "Access is denied")
            real(src, dst)
        return calls, fake

    def setUp(self):
        self.d = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.d)
        self.src, self.dst = self.d / "a", self.d / "b"
        self.src.write_bytes(b"new")
        self.dst.write_bytes(b"old")

    def test_windows_retries_a_transient_lock(self):
        calls, fake = self.flaky(2)
        with mock.patch.object(tx.os, "name", "nt"), mock.patch.object(tx.os, "replace", fake), \
                mock.patch.object(tx.time, "sleep"):
            tx.replace(self.src, self.dst)
        self.assertEqual((len(calls), self.dst.read_bytes()), (3, b"new"))

    def test_windows_gives_up_and_other_systems_never_retry(self):
        for name, failures, expect in (("nt", 99, 8), ("posix", 1, 1)):
            calls, fake = self.flaky(failures)
            with mock.patch.object(tx.os, "name", name), mock.patch.object(tx.os, "replace", fake), \
                    mock.patch.object(tx.time, "sleep"), self.assertRaises(PermissionError):
                tx.replace(self.src, self.dst)
            self.assertEqual(len(calls), expect, name)
        self.assertEqual(self.dst.read_bytes(), b"old")


class ValidationGapTests(Sandbox):
    """Input checks mutation testing found unchecked (docs/mutation-2026-12-28.md)."""

    def test_empty_strings_are_rejected(self):
        for body in ('[packages]\ninstall = [""]\n',
                     '[target]\nos_id = ""\n',
                     '[target]\nos_id = "fedora"\nvariant_id = [""]\n',
                     '[[conditional]]\nif = ""\n'):
            m = self.write_manifest("p", body)
            with self.assertRaises(ManifestError, msg=body):
                load_profile(m, "p")

    def test_a_battery_alone_makes_a_machine_portable(self):
        caps = capabilities({"power_supplies": ["BAT0"], "chassis_type": "3"})
        self.assertIn("chassis.portable", caps)
        self.assertNotIn("chassis.portable", capabilities({"power_supplies": ["AC"], "chassis_type": "3"}))

    def test_live_probe_falls_back_to_usr_lib_os_release(self):
        from ushaos.probe import LiveProbe
        (self.tmp / "live" / "usr" / "lib").mkdir(parents=True)
        (self.tmp / "live" / "usr" / "lib" / "os-release").write_text('ID=fedora\nVERSION_ID=41\n')
        self.assertEqual(LiveProbe(self.tmp / "live").os_release()["ID"], "fedora")


class MutationGapTests(Sandbox):
    """Behaviour mutation testing found unchecked (tools/mutate.py, 9ccc695)."""

    def files_profile(self, path):
        return self.write_manifest("f", f'[[files]]\npath = "{path}"\ncontent = "x\\n"\n')

    @unittest.skipUnless(os.name == "posix", "file modes exist only on the POSIX target")
    def test_a_drifted_mode_is_planned_again(self):
        # Found by the Linux mutation run (fccae47): with mode checks off, nothing failed.
        m = self.files_profile("/etc/ushaos-mode.conf")
        self.apply(self.plan("f", m))
        self.assertEqual(self.plan("f", m).actions, [])
        (self.root / "etc" / "ushaos-mode.conf").chmod(0o600)
        (a,) = self.plan("f", m).actions
        self.assertEqual((a["path"], a["mode"], a["exists"]), ("/etc/ushaos-mode.conf", "0644", True))
        self.apply(self.plan("f", m))
        self.assertEqual((self.root / "etc" / "ushaos-mode.conf").stat().st_mode & 0o777, 0o644)

    @unittest.skipUnless(os.name == "posix", "file modes exist only on the POSIX target")
    def test_a_drifted_os_release_mode_is_planned_again(self):
        self.apply()
        (self.root / "etc" / "os-release").chmod(0o600)
        self.assertEqual([a["path"] for a in self.plan().actions], ["/etc/os-release"])

    def test_rollback_removes_only_the_directories_apply_created(self):
        keep = self.root / "etc" / "ushaos-gap"
        keep.mkdir(parents=True)
        m = self.files_profile("/etc/ushaos-gap/a/b/new.conf")
        path = self.apply(self.plan("f", m))
        self.assertTrue((keep / "a" / "b" / "new.conf").is_file())
        tx.rollback(path, self.probe(), tx.FixtureBackend(self.probe(), self.state))
        self.assertEqual((keep.is_dir(), (keep / "a").exists()), (True, False),
                         "created a/ and a/b/ go; the existing parent stays")

    def test_rollback_keeps_a_created_directory_the_user_filled(self):
        m = self.files_profile("/etc/ushaos-gap2/a/new.conf")
        path = self.apply(self.plan("f", m))
        (self.root / "etc" / "ushaos-gap2" / "mine.txt").write_text("user data", encoding="utf-8")
        tx.rollback(path, self.probe(), tx.FixtureBackend(self.probe(), self.state))
        self.assertFalse((self.root / "etc" / "ushaos-gap2" / "a").exists())
        self.assertEqual((self.root / "etc" / "ushaos-gap2" / "mine.txt").read_text(encoding="utf-8"), "user data")

    def test_dnf_failure_is_an_apply_error(self):
        b = tx.DnfBackend()
        with mock.patch.object(tx.subprocess, "run", return_value=mock.Mock(returncode=1)) as run:
            with self.assertRaises(tx.ApplyError):
                b.install(["htop"])
            self.assertEqual(run.call_args.args[0][:2], ["dnf", "install"])
        with mock.patch.object(tx.subprocess, "run", return_value=mock.Mock(returncode=0)):
            b.install(["htop"])  # success raises nothing

    def test_unschedulable_confirm_timer_is_an_error_and_cli_rolls_back(self):
        """apply --confirm without its timer would be a change nobody reverts."""
        from ushaos import cli
        before = self.state.read_bytes()
        err = tx.ApplyError("could not schedule")
        with mock.patch.object(cli.tx, "require_confirmation", side_effect=err), \
                mock.patch("sys.stdout"), mock.patch("sys.stderr"):
            code = cli.main(["--fixture", str(self.state), "--root", str(self.root), "apply", "--confirm", "5"])
        self.assertEqual(code, 1)
        self.assertEqual(sorted(json.loads(self.state.read_bytes())["packages"]),
                         sorted(json.loads(before)["packages"]), "rolled back at once")
        path = self.apply()
        with mock.patch.object(tx.subprocess, "run", return_value=mock.Mock(returncode=1, stderr="no systemd")):
            with self.assertRaises(tx.ApplyError):
                tx.require_confirmation(path, 5, live=True)
        with mock.patch.object(tx.subprocess, "run") as run:
            tx.require_confirmation(path, 5, live=False)
            run.assert_not_called()

    def test_a_file_under_a_regular_file_is_refused_at_any_depth(self):
        """plan.py:126: every parent up to the root is checked, not only the first."""
        (self.root / "etc" / "ushaos-afile").write_text("x", encoding="utf-8")
        m = self.files_profile("/etc/ushaos-afile/a/new.conf")
        errors = self.plan("f", m).errors
        self.assertTrue(any("not a directory" in e for e in errors), errors)

    def test_plan_marks_new_and_existing_files(self):
        (self.root / "etc" / "ushaos-old.conf").write_text("old\n", encoding="utf-8")
        m = self.write_manifest("f", '[[files]]\npath = "/etc/ushaos-old.conf"\ncontent = "x\\n"\n'
                                     '[[files]]\npath = "/etc/ushaos-new.conf"\ncontent = "x\\n"\n')
        p = self.plan("f", m)
        exists = {a["path"]: a["exists"] for a in p.actions if a["op"] == "file"}
        self.assertEqual(exists, {"/etc/ushaos-old.conf": True, "/etc/ushaos-new.conf": False})
        text = planner.summary(p)
        self.assertIn("file     /etc/ushaos-old.conf (update", text)
        self.assertIn("file     /etc/ushaos-new.conf (create", text)

    def test_summary_shows_kde_changes(self):
        text = planner.summary(self.plan())
        self.assertRegex(text, r"(?m)^kde      /etc/xdg/kdeglobals \[KDE\] SingleClick: ")
        self.assertRegex(text, r"(?m)^install  ")

    def test_rebrand_adds_a_pretty_name_when_fedora_has_none(self):
        out = planner.parse_os_release(planner.rebrand('NAME="Fedora Linux"\nID=fedora\n', "UshaOS"))
        self.assertEqual((out["NAME"], out["PRETTY_NAME"], out["ID"]), ("UshaOS", "UshaOS", "fedora"))

    def test_files_only_rollback_ignores_later_package_changes(self):
        """apply.py:301: the "packages changed since" guard protects package
        steps only; undoing file changes never depends on unrelated software."""
        m = self.files_profile("/etc/ushaos-gap3/new.conf")
        path = self.apply(self.plan("f", m))
        tx.FixtureBackend(self.probe(), self.state).install(["user-app"])
        tx.rollback(path, self.probe(), tx.FixtureBackend(self.probe(), self.state))
        self.assertFalse((self.root / "etc" / "ushaos-gap3" / "new.conf").exists())
        self.assertIn("user-app", self.probe().installed_packages())

    def test_confirm_with_nothing_pending_says_so(self):
        """apply.py:284: confirm reports False when no rollback is pending."""
        path = self.apply()
        self.assertFalse(tx.confirm(path, live=False))
        from ushaos import cli
        import io, contextlib
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            cli.main(["--fixture", str(self.state), "--root", str(self.root), "confirm"])
        self.assertIn("needs no confirmation", out.getvalue())


class CrashBackend(tx.FixtureBackend):
    """Applies the install, then dies before the journal records completion."""

    def __init__(self, probe, state_file, before_action=False):
        super().__init__(probe, state_file)
        self.before_action = before_action

    def install(self, pkgs):
        if not self.before_action:
            super().install(pkgs)
        raise OSError("simulated crash")


class RecoveryTests(Sandbox):
    def _crash(self, before_action):
        probe = self.probe()
        p = planner.build(load_profile(MANIFESTS, "desktop"), probe)
        with self.assertRaises(OSError):
            tx.apply(p, probe, CrashBackend(probe, self.state, before_action))
        [t] = tx.list_transactions(self.probe())
        step = json.loads((t / "journal.json").read_text())["steps"][-1]
        self.assertEqual((step["op"], step["done"]), ("install", False))
        return t

    def test_crash_after_install_is_rolled_back(self):
        before = self.probe().installed_packages()
        t = self._crash(before_action=False)
        self.assertIn("powertop", self.probe().installed_packages())
        tx.rollback(t, self.probe(), tx.FixtureBackend(self.probe(), self.state))
        self.assertEqual(self.probe().installed_packages(), before)

    def test_crash_before_install_removes_nothing(self):
        removed = []

        class Spy(tx.FixtureBackend):
            def remove(self, pkgs):
                removed.extend(pkgs)
                super().remove(pkgs)

        t = self._crash(before_action=True)
        tx.rollback(t, self.probe(), Spy(self.probe(), self.state))
        self.assertEqual(removed, [], "must not remove packages the user already had")

    def test_concurrent_transactions_refused(self):
        with tx.exclusive(self.probe()):
            with self.assertRaisesRegex(tx.ApplyError, "in progress"):
                with tx.exclusive(self.probe()):
                    pass
        with tx.exclusive(self.probe()):
            pass  # released after the holder exits

    def test_a_waiting_change_queues_behind_the_running_one(self):
        import threading
        held = tx.exclusive(self.probe())
        held.__enter__()
        threading.Timer(0.6, held.__exit__, (None, None, None)).start()
        lines = []
        with tx.exclusive(self.probe(), wait=10, log=lines.append):
            pass
        self.assertTrue(lines and lines[0].startswith("waiting for another UshaOS change"), lines)
        with tx.exclusive(self.probe()):
            with self.assertRaisesRegex(tx.ApplyError, "still in progress after 0.3 s"):
                with tx.exclusive(self.probe(), wait=0.3):
                    pass

    def test_file_and_kde_on_same_file_rejected(self):
        m = self.write_manifest("a", '[[files]]\npath = "/etc/xdg/kdeglobals"\ncontent = ""\n'
                                     '[[kde]]\nfile = "kdeglobals"\ngroup = "KDE"\nkey = "k"\nvalue = "v"\n')
        with self.assertRaisesRegex(ManifestError, "both as a file"):
            load_profile(m, "a")


class DepBackend(tx.FixtureBackend):
    """Fixture dnf: pulls in dependencies on install and, on remove, cleans
    dependencies nothing else needs, except protected ones."""
    DEPS = {"kate": ["libkate", "libshared"], "ark": ["libshared"]}
    WEAK = {"kate": ["codec"]}  # installed, but not cleaned on remove (dnf5)
    PROTECTED: set = set()

    def install(self, pkgs):
        extra = {d for p in pkgs for d in self.DEPS.get(p, []) + self.WEAK.get(p, [])}
        super().install(set(pkgs) | extra)

    def remove(self, pkgs):
        if set(pkgs) & self.PROTECTED:
            raise tx.ApplyError("dnf remove failed: protected")
        left = self.probe.installed_packages() - set(pkgs)
        needed = {d for p in left for d in self.DEPS.get(p, [])}
        orphans = {d for p in pkgs for d in self.DEPS.get(p, [])} - needed - self.PROTECTED
        super().remove(set(pkgs) | orphans)


class DependencyRollbackTests(Sandbox):
    def setUp(self):
        super().setUp()
        data = json.loads(self.state.read_text())
        data["packages"].remove("kate")  # so the plan installs kate and its deps
        self.state.write_text(json.dumps(data))

    def _apply(self):
        probe = self.probe()
        return tx.apply(planner.build(load_profile(MANIFESTS, "desktop"), probe), probe, DepBackend(probe, self.state))

    def test_rollback_removes_pulled_in_dependencies(self):
        before = self.probe().installed_packages()
        t = self._apply()
        self.assertTrue({"libkate", "libshared", "codec"} <= self.probe().installed_packages())
        probe = self.probe()
        tx.rollback(t, probe, DepBackend(probe, self.state))
        self.assertEqual(self.probe().installed_packages(), before)

    def test_rollback_refused_after_later_package_changes(self):
        t = self._apply()
        probe = self.probe()
        DepBackend(probe, self.state).install(["user-app"])  # user installs something later
        probe = self.probe()
        with self.assertRaisesRegex(tx.ApplyError, "changed since"):
            tx.rollback(t, probe, DepBackend(probe, self.state))
        self.assertIn("user-app", self.probe().installed_packages())

    def test_dependencies_dnf_keeps_are_reported(self):
        DepBackend.PROTECTED = {"libshared"}
        try:
            before = self.probe().installed_packages()
            t = self._apply()
            probe = self.probe()
            out = tx.rollback(t, probe, DepBackend(probe, self.state))
        finally:
            DepBackend.PROTECTED = set()
        self.assertIn("kept by dnf libshared", out)
        self.assertEqual(self.probe().installed_packages(), before | {"libshared"})


class IdentityTests(Sandbox):
    """Text-only branding (ADR 0012): NAME says UshaOS, the ID stays Fedora's."""

    def test_rebrand_keeps_fedora_ids_and_drops_the_logo(self):
        base = (self.root / "usr/lib/os-release").read_text()
        out = planner.parse_os_release(planner.rebrand(base, "UshaOS"))
        self.assertEqual(out["NAME"], "UshaOS")
        self.assertEqual(out["PRETTY_NAME"], "UshaOS 41 (KDE Plasma)")  # no "Fedora" (backlog 67)
        self.assertEqual(out["DEFAULT_HOSTNAME"], "ushaos")
        self.assertEqual((out["ID"], out["VERSION_ID"], out["VARIANT_ID"]), ("fedora", "41", "kde"))
        self.assertNotIn("LOGO", out)

    def test_name_is_validated(self):
        for bad in ('Usha"OS', "Usha$OS", "", "x" * 41, "Usha\nOS"):
            m = self.write_manifest("p", f"[identity]\nname = {json.dumps(bad)}\n")
            with self.assertRaises(ManifestError, msg=bad):
                load_profile(m, "p")

    def test_follows_a_fedora_upgrade(self):
        self.apply()
        base = self.root / "usr/lib/os-release"
        base.write_text(base.read_text().replace("41", "42"))
        (a,) = self.plan().actions
        self.assertEqual(a["path"], "/etc/os-release")
        self.assertIn('PRETTY_NAME="UshaOS 42 (KDE Plasma)"', a["content"])

    @unittest.skipUnless(hasattr(os, "symlink") and os.name == "posix", "Fedora's link: POSIX only")
    def test_replaces_fedoras_link_and_rollback_restores_the_link(self):
        link = self.root / "etc/os-release"
        os.symlink("../usr/lib/os-release", link)
        t = self.apply()
        self.assertFalse(link.is_symlink())
        self.assertIn('NAME="UshaOS"', link.read_text())
        self.assertEqual(self.plan().actions, [], "second plan must be empty")
        tx.rollback(t, self.probe(), tx.FixtureBackend(self.probe(), self.state))
        self.assertTrue(link.is_symlink())
        self.assertEqual(os.readlink(link), "../usr/lib/os-release")
        self.assertFalse((self.root / "etc/.os-release.ushaos-tmp").exists())


class FeatureTests(Sandbox):
    def test_hardware_neutral_plan_for_image_builds(self):
        p = planner.build(load_profile(MANIFESTS, "desktop"), self.probe(), {"lexe"}, hardware=False)
        self.assertEqual(p.errors, [])
        installs = [q for a in p.actions if a["op"] == "install" for q in a["packages"]]
        self.assertNotIn("powertop", installs, "build-host hardware must not leak into an image")
        self.assertIn("bubblewrap", installs)
        self.assertFalse(any(c.startswith(("cpu.", "gpu.", "virt.", "chassis.")) for c in p.capabilities))

    def test_userns_capability(self):
        self.assertIn("kernel.userns", capabilities({"max_user_namespaces": "63000"}))
        self.assertNotIn("kernel.userns", capabilities({"max_user_namespaces": "0"}))
        self.assertNotIn("kernel.userns", capabilities({}))

    def test_vpn_feature_pins_protons_repository_and_rolls_back(self):
        self.assertNotIn("proton-vpn-cli", str(self.plan().actions), "opt-in only")
        probe = self.probe()
        p = planner.build(load_profile(MANIFESTS, "desktop"), probe, {"vpn"})
        self.assertEqual(p.errors, [])
        paths = [a.get("path") for a in p.actions]
        key = paths.index("/etc/pki/rpm-gpg/ushaos-protonvpn.asc")
        rp = paths.index("/etc/yum.repos.d/protonvpn-stable.repo")
        first_install = next(i for i, a in enumerate(p.actions) if a["op"] == "install")
        self.assertLess(key, rp, "the key is written before the repository that names it")
        self.assertLess(rp, first_install, "the repository exists before dnf runs")
        repo = p.actions[rp]["content"]
        self.assertIn("gpgcheck=1", repo)
        self.assertIn("gpgkey=file:///etc/pki/rpm-gpg/ushaos-protonvpn.asc", repo, "never fetch a key at apply time")
        self.assertIn("proton-vpn-cli", p.managed)
        t = tx.apply(p, probe, tx.FixtureBackend(probe, self.state))
        self.assertEqual(self.plan().actions, [], "vpn stays enabled: re-plan empty")
        tx.rollback(t, self.probe(), tx.FixtureBackend(self.probe(), self.state))
        self.assertFalse((self.root / "etc/yum.repos.d/protonvpn-stable.repo").exists())
        self.assertNotIn("proton-vpn-cli", self.probe().installed_packages())

    def test_lexe_off_by_default_and_installs_prerequisites_when_enabled(self):
        self.assertNotIn("bubblewrap", self.plan().managed)
        p = planner.build(load_profile(MANIFESTS, "desktop"), self.probe(), {"lexe"})
        self.assertTrue({"bubblewrap", "libsodium"} <= set(p.managed))
        self.assertEqual(p.errors, [])

    def test_lexe_without_user_namespaces_fails_closed(self):
        data = json.loads(self.state.read_text())
        data["hardware"]["max_user_namespaces"] = "0"
        self.state.write_text(json.dumps(data))
        p = planner.build(load_profile(MANIFESTS, "desktop"), self.probe(), {"lexe"})
        self.assertTrue(any("kernel.userns" in e for e in p.errors))

    def test_feature_persists_until_disabled(self):
        probe = self.probe()
        prof = load_profile(MANIFESTS, "desktop")
        tx.apply(planner.build(prof, probe, {"lexe"}), probe, tx.FixtureBackend(probe, self.state))
        again = planner.build(prof, self.probe())
        self.assertEqual(again.actions, [], "enabled feature must be remembered")
        off = planner.build(prof, self.probe(), disable={"lexe"})
        self.assertEqual(off.actions[0], {"op": "remove", "packages": ["bubblewrap", "libsodium"],
                                          "unneeded_only": True})
        probe = self.probe()
        tx.apply(off, probe, tx.FixtureBackend(probe, self.state))
        self.assertEqual(planner.build(prof, self.probe()).actions, [])

class FeatureRemovalTests(Sandbox):
    """Unticking one app removes what that feature brought, and only that
    (first human boot, backlog 49: it ran a full revert and stopped halfway)."""

    BODY = ('[[conditional]]\nif = "feature.app"\ninstall = ["appx", "kate"]\nflatpak = ["org.x.App"]\n'
            '[[conditional.files]]\npath = "/etc/ushaos-app.conf"\ncontent = "on\\n"\n'
            '[[conditional.files]]\npath = "/etc/fedora-owned.conf"\ncontent = "ushaos\\n"\n'
            '[[conditional]]\nif = "feature.other"\ninstall = ["libother"]\n')

    def setUp(self):
        super().setUp()
        (self.root / "etc").mkdir(parents=True, exist_ok=True)
        (self.root / "etc" / "fedora-owned.conf").write_bytes(b"fedora original\n")
        self.prof = load_profile(self.write_manifest("p", self.BODY), "p")

    def build(self, **kw):
        return planner.build(self.prof, self.probe(), hardware=False, **kw)

    def run_plan(self, p):
        probe = self.probe()
        return tx.apply(p, probe, tx.FixtureBackend(probe, self.state))

    def packages(self):
        return self.probe().installed_packages()

    def test_disable_removes_only_what_the_feature_added_and_rolls_back_exactly(self):
        self.run_plan(self.build(enable={"app", "other"}))
        before = {p: (self.root / p).read_bytes() for p in ("etc/ushaos-app.conf", "etc/fedora-owned.conf")}
        pkgs_before = self.packages()
        off = self.build(disable={"app"})
        self.assertEqual(off.errors, [])
        # kate was installed before UshaOS: never UshaOS's to remove.
        self.assertIn({"op": "remove", "packages": ["appx", "flatpak:org.x.App"], "unneeded_only": True},
                      off.actions)
        t = self.run_plan(off)
        self.assertTrue({"kate", "libother"} <= self.packages())
        self.assertFalse({"appx", "flatpak:org.x.App"} & self.packages())
        self.assertFalse((self.root / "etc" / "ushaos-app.conf").exists())
        self.assertEqual((self.root / "etc" / "fedora-owned.conf").read_bytes(), b"fedora original\n")
        self.assertEqual(self.build().actions, [], "re-plan after disabling must be empty")
        tx.rollback(t, self.probe(), tx.FixtureBackend(self.probe(), self.state))
        self.assertEqual(self.packages(), pkgs_before)
        for p, data in before.items():
            self.assertEqual((self.root / p).read_bytes(), data)
        self.assertEqual(self.build().actions, [])

    def test_a_package_other_software_needs_is_kept_and_reported(self):
        self.run_plan(self.build(enable={"app"}))
        data = json.loads(self.state.read_text())
        data["needed"] = ["appx"]
        self.state.write_text(json.dumps(data))
        t = self.run_plan(self.build(disable={"app"}))
        self.assertIn("appx", self.packages())
        self.assertNotIn("flatpak:org.x.App", self.packages())
        steps = json.loads((t / "journal.json").read_text())["steps"]
        self.assertEqual([s.get("kept") for s in steps if s["op"] == "remove"], [["appx"]])
        self.assertEqual(self.build().actions, [], "a kept package is not retried")

    def test_a_package_the_user_reinstalls_after_a_disable_is_theirs(self):
        self.run_plan(self.build(enable={"app"}))
        self.run_plan(self.build(disable={"app"}))
        data = json.loads(self.state.read_text())
        data["packages"].append("appx")  # the user's own `dnf install appx`
        self.state.write_text(json.dumps(data))
        (self.root / "etc" / "ushaos-app.conf").write_bytes(b"mine\n")
        self.run_plan(self.build(enable={"app"}))
        self.run_plan(self.build(disable={"app"}))
        self.assertIn("appx", self.packages())
        self.assertEqual((self.root / "etc" / "ushaos-app.conf").read_bytes(), b"mine\n")

    def test_dependencies_and_signing_keys_the_feature_pulled_in_go_with_it(self):
        class KeyBackend(tx.FixtureBackend):
            def install(self, pkgs):
                extra = {"gpg-pubkey-abc-1", "libappx"} if "appx" in pkgs else set()
                super().install(set(pkgs) | extra)
        probe = self.probe()
        tx.apply(self.build(enable={"app"}), probe, KeyBackend(probe, self.state))
        self.run_plan(self.build(disable={"app"}))
        self.assertFalse({"gpg-pubkey-abc-1", "libappx", "appx"} & self.packages())

    def test_deps_of_an_install_shared_with_the_profile_stay(self):
        class DesktopBackend(tx.FixtureBackend):  # one install for the desktop and the app together
            def install(self, pkgs):
                extra = {"udisks2", "btrfs-progs"} if "libother" in pkgs else set()
                super().install(set(pkgs) | extra)
        probe = self.probe()
        tx.apply(self.build(enable={"app", "other"}), probe, DesktopBackend(probe, self.state))
        self.run_plan(self.build(disable={"app"}))
        self.assertTrue({"udisks2", "btrfs-progs", "libother"} <= self.packages())
        self.assertFalse({"appx", "flatpak:org.x.App"} & self.packages())

    def test_undoing_a_removed_signing_key_does_not_ask_dnf_for_it(self):
        class KeyBackend(tx.FixtureBackend):
            def install(self, pkgs):
                if any(p.startswith("gpg-pubkey-") for p in pkgs):
                    raise tx.ApplyError("dnf install failed with exit code 1")
                super().install(set(pkgs) | ({"gpg-pubkey-abc-1"} if "appx" in pkgs else set()))
        probe = self.probe()
        tx.apply(self.build(enable={"app"}), probe, KeyBackend(probe, self.state))
        probe = self.probe()
        t = tx.apply(self.build(disable={"app"}), probe, KeyBackend(probe, self.state))
        probe = self.probe()
        tx.rollback(t, probe, KeyBackend(probe, self.state))
        self.assertIn("appx", self.packages())

    def test_a_default_feature_turned_off_stays_off(self):
        prof = load_profile(self.write_manifest("d", self.BODY + '[features]\nenable = ["other"]\n'), "d")
        probe = self.probe()
        tx.apply(planner.build(prof, probe, hardware=False), probe, tx.FixtureBackend(probe, self.state))
        probe = self.probe()
        tx.apply(planner.build(prof, probe, disable={"other"}, hardware=False), probe,
                 tx.FixtureBackend(probe, self.state))
        again = planner.build(prof, self.probe(), hardware=False)
        self.assertNotIn("other", again.features)
        self.assertEqual(again.actions, [], "re-plan after turning a default off must be empty")
        self.assertNotIn("libother", self.packages())
        back = planner.build(prof, self.probe(), enable={"other"}, hardware=False)
        self.assertIn("other", back.features)

    def test_revert_after_a_disable_reaches_plain_fedora(self):
        original = self.packages()
        self.run_plan(self.build(enable={"app"}))
        self.run_plan(self.build(disable={"app"}))
        real_install = tx.FixtureBackend.install

        def different_deps(backend, pkgs):  # reinstalling pulls a newer dependency set
            real_install(backend, set(pkgs) | ({"libnew"} if "appx" in pkgs else set()))
        with mock.patch.object(tx.FixtureBackend, "install", different_deps):
            probe = self.probe()
            tx.revert(probe, tx.FixtureBackend(probe, self.state))
        self.assertEqual(self.packages() - {"libnew"}, original)  # dnf, unlike the fixture, cleans it
        self.assertFalse((self.root / "etc" / "ushaos-app.conf").exists())
        self.assertEqual((self.root / "etc" / "fedora-owned.conf").read_bytes(), b"fedora original\n")

    def test_a_failed_change_is_undone_by_the_cli(self):
        from ushaos.cli import main
        self.run_plan(self.build(enable={"app"}))
        pkgs = self.packages()
        conf = (self.root / "etc" / "ushaos-app.conf").read_bytes()
        real_remove = tx.FixtureBackend.remove

        def flatpak_then_dnf_refuses(backend, names):  # what happened on the first human boot
            real_remove(backend, [n for n in names if n.startswith("flatpak:")])
            raise tx.ApplyError("dnf remove failed with exit code 1")
        fx = ["--fixture", str(self.state), "--root", str(self.root), "--no-hardware",
              "--manifests", str(self.tmp / "m")]
        with mock.patch.object(tx.FixtureBackend, "remove_unneeded", flatpak_then_dnf_refuses), \
                mock.patch("sys.stdout"), mock.patch("sys.stderr"):
            code = main([*fx, "apply", "--profile", "p", "--disable", "app", "--yes"])
        self.assertEqual(code, 1)
        self.assertEqual(self.packages(), pkgs, "the flatpak removed before the failure is back")
        self.assertEqual((self.root / "etc" / "ushaos-app.conf").read_bytes(), conf)
        last = tx.list_transactions(self.probe())[-1]
        self.assertEqual(json.loads((last / "journal.json").read_text())["status"], "rolled-back")


if __name__ == "__main__":
    unittest.main()
