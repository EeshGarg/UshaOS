"""Property-based, fuzz and crash-injection tests (stdlib only, seeded).

Every case is generated from a fixed seed, so failures reproduce exactly.
Set USHAOS_PROP_SEED to explore other inputs and USHAOS_PROP_SCALE to run
more cases (for example USHAOS_PROP_SCALE=20 for a long soak).
"""

import json
import os
import random
import shutil
import tempfile
import tomllib
import unittest
from pathlib import Path
from unittest import mock

from ushaos import apply as tx
from ushaos import kconfig
from ushaos import plan as planner
from ushaos.hardware import capabilities
from ushaos.manifest import ManifestError, load_profile
from ushaos.probe import FixtureProbe
from tests.test_core import DepBackend

REPO = Path(__file__).resolve().parent.parent
MANIFESTS = REPO / "manifests"
FIXTURE = REPO / "tests" / "fixtures" / "fedora-kde-41"
SEED = int(os.environ.get("USHAOS_PROP_SEED", "20261223"))
SCALE = max(1, int(os.environ.get("USHAOS_PROP_SCALE", "1")))
OWN = ("var/lib/ushaos/transactions", "var/lib/ushaos/lock")


def rng(name: str) -> random.Random:
    return random.Random(f"{SEED}:{name}")


class Env:
    """A disposable fixture system."""

    def __init__(self):
        self.tmp = Path(tempfile.mkdtemp())
        shutil.copytree(FIXTURE, self.tmp / "fx")
        self.state = self.tmp / "fx" / "state.json"
        self.root = self.tmp / "fx" / "root"

    def close(self):
        shutil.rmtree(self.tmp)

    def probe(self):
        return FixtureProbe(self.state, self.root)

    def backend(self, probe=None):
        probe = probe or self.probe()
        return tx.FixtureBackend(probe, self.state)

    def snapshot(self):
        """Everything rollback must restore: the tree (minus UshaOS's own
        transaction records), file bytes and modes, and the package set."""
        tree = {}
        for p in sorted(self.root.rglob("*")):
            rel = p.relative_to(self.root).as_posix()
            if any(rel == o or rel.startswith(o + "/") for o in OWN):
                continue
            if "var/lib/ushaos".startswith(rel) and p.is_dir():
                continue  # parents of the transaction store
            mode = p.stat().st_mode & 0o777 if os.name == "posix" else None
            tree[rel] = (p.read_bytes() if p.is_file() else "<dir>", mode)
        return tree, sorted(json.loads(self.state.read_text())["packages"])


class Crash(BaseException):
    """Process death: not an Exception, so no handler in apply() swallows it."""


def crashing_writes(after: int, torn: bool):
    """Patch atomic_write so the process 'dies' on write number after+1:
    that write and every later one never happen. A torn crash leaves the
    temporary file behind, as a power cut between write and rename would."""
    real, calls = tx.atomic_write, [0]

    def fake(path, data, mode=None):
        calls[0] += 1
        if calls[0] > after:
            if torn and calls[0] == after + 1:
                Path(path).parent.mkdir(parents=True, exist_ok=True)
                tx.tmp_path(Path(path)).write_bytes(data[: len(data) // 2])
            raise Crash()
        real(path, data, mode)

    return mock.patch.object(tx, "atomic_write", fake)


# --------------------------------------------------------------------------
# KConfig editor


GROUPS = ["General", "KDE", "A/B", "A", "Icons"]
KEYS = ["k", "SingleClick", "Name", "x.y", "a b"]
VALUES = ["", "v", "false", "a b", "x=y", "[z]", "#nc", "\u00fc", "1"]
NOISY = " \t=#[]/\n\rab;"


def random_doc(r: random.Random) -> str:
    lines = []
    for _ in range(r.randrange(12)):
        kind = r.randrange(7)
        if kind == 0:
            lines.append("".join(f"[{p}]" for p in r.choice(GROUPS).split("/")))
        elif kind == 1:
            lines.append(f"{r.choice(KEYS)}={r.choice(VALUES)}")
        elif kind == 2:
            lines.append(f" {r.choice(KEYS)} = {r.choice(VALUES)} ")
        elif kind == 3:
            lines.append(f"# {r.choice(KEYS)}=commented")
        elif kind == 4:
            lines.append("")
        elif kind == 5:
            lines.append("Name[de]=lokal")
        else:
            lines.append("no equals sign here")
    return "\n".join(lines) + ("\n" if r.random() < 0.7 else "")


def is_subsequence(small, big):
    it = iter(big)
    return all(any(x == y for y in it) for x in small)


class KConfigProperties(unittest.TestCase):
    def test_set_value_properties(self):
        r = rng("kconfig")
        for case in range(400 * SCALE):
            doc, g, k, v = random_doc(r), r.choice(GROUPS), r.choice(KEYS), r.choice(VALUES)
            ctx = f"seed={SEED} case={case} doc={doc!r} set {g}/{k}={v!r}"
            out = kconfig.set_value(doc, g, k, v)
            self.assertEqual(kconfig.get(out, g, k), v, ctx)
            self.assertEqual(kconfig.set_value(out, g, k, v), out, "not idempotent: " + ctx)
            for g2 in GROUPS:
                for k2 in KEYS:
                    if (g2, k2) != (g, k):
                        self.assertEqual(kconfig.get(out, g2, k2), kconfig.get(doc, g2, k2),
                                         f"{g2}/{k2} disturbed: {ctx}")
            before, after = doc.splitlines(), out.splitlines()
            replaced = (len(before) == len(after)
                        and sum(a != b for a, b in zip(before, after)) <= 1)
            header = "".join(f"[{p}]" for p in g.split("/"))
            inserted = (is_subsequence(before, after) and len(after) - len(before) <= 3
                        and set(after) - set(before) <= {"", header, f"{k}={v}"})
            self.assertTrue(replaced or inserted, "unrelated lines changed: " + ctx)

    def test_crlf_files_keep_their_line_endings(self):
        r = rng("kconfig-crlf")
        for case in range(200 * SCALE):
            doc = random_doc(r).replace("\n", "\r\n")
            if "\r\n" not in doc:
                continue  # an empty file has no line-ending style to keep
            g, k, v = r.choice(GROUPS), r.choice(KEYS), r.choice(VALUES)
            out = kconfig.set_value(doc, g, k, v)
            self.assertNotIn("\n", out.replace("\r\n", ""), f"seed={SEED} case={case} {doc!r}")
            self.assertEqual(kconfig.get(out, g, k), v)

    def test_accepted_settings_always_converge(self):
        """Whatever validate() accepts must read back exactly; otherwise a
        plan containing it would never become empty."""
        r = rng("kconfig-noise")

        def noise():
            return "".join(r.choice(NOISY) for _ in range(r.randrange(5)))

        accepted = 0
        for case in range(1500 * SCALE):
            g, k, v = noise() or "G", noise(), noise()
            try:
                kconfig.validate(g, k, v)
            except ValueError:
                with self.assertRaises(ValueError):
                    kconfig.set_value("", g, k, v)
                continue
            accepted += 1
            doc = random_doc(r)
            out = kconfig.set_value(doc, g, k, v)
            self.assertEqual(kconfig.get(out, g, k), v, f"seed={SEED} case={case} {g!r} {k!r} {v!r}")
        self.assertGreater(accepted, 0, "generator never produced a valid setting")


# --------------------------------------------------------------------------
# Manifest fuzzing

STRINGS = ["", "kate", "fastfetch", "-rf", "../x", "/etc/a", "/etc/a/b", "/etc/xdg/kdeglobals",
           "/var/lib/ushaos/state.json", "/etc/", "//etc/x", "/etc/./x", "0644", "0999", "755",
           "kdeglobals", "kwinrc", "..", ".hidden", "v ", "a:b", "KDE", "A/B", " k", "v ", "a\nb", "true",
           "feature.lexe", "chassis.portable", "lexe", "x=y", "fedora", "kde", "41", "\u00fc"]


def toml_value(v) -> str:
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)):
        return repr(v)
    if isinstance(v, str):
        return json.dumps(v)  # JSON string escapes are valid TOML basic strings
    if isinstance(v, list):
        return "[" + ", ".join(toml_value(x) for x in v) + "]"
    return "{" + ", ".join(f"{json.dumps(k)} = {toml_value(x)}" for k, x in v.items()) + "}"


def to_toml(doc: dict) -> str:
    return "".join(f"{json.dumps(k)} = {toml_value(v)}\n" for k, v in doc.items())


def junk(r: random.Random, depth=0):
    kind = r.randrange(7 if depth < 2 else 4)
    if kind == 0:
        return r.choice(STRINGS)
    if kind == 1:
        return r.choice([0, 1, -1, 41, 10 ** 12])
    if kind == 2:
        return r.random() < 0.5
    if kind == 3:
        return 1.5
    if kind == 4:
        return [r.choice(STRINGS) for _ in range(r.randrange(3))]
    if kind == 5:
        return {r.choice(["path", "file", "x", "install"]): junk(r, depth + 1)}
    return [junk(r, depth + 1) for _ in range(r.randrange(3))]


def maybe(r, good, p=0.8):
    return good() if r.random() < p else junk(r)


def random_manifest(r: random.Random) -> dict:
    pkgs = lambda: [r.choice(STRINGS[:6] + ["htop", "powertop", "kate"]) for _ in range(r.randrange(4))]
    doc = {"schema": maybe(r, lambda: 1, 0.95), "id": maybe(r, lambda: "p", 0.95)}
    if r.random() < 0.3:
        doc["target"] = maybe(r, lambda: {"min_version": r.choice([0, 41, 99])})
    if r.random() < 0.6:
        doc["packages"] = maybe(r, lambda: {r.choice(["install", "remove"]): pkgs()})
    if r.random() < 0.5:
        doc["files"] = maybe(r, lambda: [
            {"path": r.choice(STRINGS), "content": maybe(r, lambda: r.choice(STRINGS)),
             **({"mode": r.choice(STRINGS + ["0600", "0755"])} if r.random() < 0.5 else {})}
            for _ in range(r.randrange(3))])
    if r.random() < 0.6:
        doc["kde"] = maybe(r, lambda: [
            {f: maybe(r, lambda: r.choice(STRINGS), 0.9) for f in ("file", "group", "key", "value")
             if r.random() < 0.95}
            for _ in range(r.randrange(3))])
    if r.random() < 0.3:
        doc["conditional"] = maybe(r, lambda: [{"if": r.choice(STRINGS), "install": pkgs()}])
    if r.random() < 0.2:
        doc["features"] = maybe(r, lambda: {"enable": [r.choice(["lexe", "x"])]})
    if r.random() < 0.05:
        doc[r.choice(["extra", "Packages", "extends"])] = junk(r)
    return doc


def mutate_text(r: random.Random, text: str) -> str:
    for _ in range(r.randrange(1, 4)):
        i = r.randrange(len(text) + 1)
        op = r.randrange(3)
        if op == 0:
            text = text[:i] + text[i + r.randrange(1, 8):]
        elif op == 1:
            text = text[:i] + r.choice(['"', "=", "[", "]]", "\n", '"\\n"', "-x", "..", ",", "{", "\x00"]) + text[i:]
        else:
            lines = text.splitlines(keepends=True)
            if lines:
                text = "".join(lines + [r.choice(lines)])
    return text


class ManifestFuzz(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        (self.tmp / "profiles").mkdir()

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def load(self, text: str):
        (self.tmp / "profiles" / "p.toml").write_bytes(text.encode("utf-8", "surrogatepass"))
        return load_profile(self.tmp, "p")

    def test_malformed_text_only_raises_manifest_error(self):
        r = rng("manifest-text")
        src = (MANIFESTS / "profiles" / "desktop.toml").read_text(encoding="utf-8")
        src = src.replace('id = "desktop"', 'id = "p"').replace('extends = ["base"]', "")
        for case in range(300 * SCALE):
            text = mutate_text(r, src)
            try:
                self.load(text)
            except ManifestError:
                pass
            except Exception as e:  # pragma: no cover - the failure being tested for
                self.fail(f"seed={SEED} case={case}: {type(e).__name__}: {e}\n{text}")

    def test_structured_manifests_are_rejected_or_converge_and_roll_back(self):
        """Accepted + compatible implies: apply works, the re-plan is empty,
        and rollback restores the system exactly."""
        r = rng("manifest-structured")
        outcomes = {"rejected": 0, "incompatible": 0, "applied": 0}
        for case in range(250 * SCALE):
            doc = random_manifest(r)
            text = to_toml(doc)
            ctx = f"seed={SEED} case={case}\n{text}"
            tomllib.loads(text)  # the generator itself must emit valid TOML
            try:
                profile = self.load(text)
            except ManifestError:
                outcomes["rejected"] += 1
                continue
            except Exception as e:  # pragma: no cover
                self.fail(f"{type(e).__name__}: {e}\n{ctx}")
            env = Env()
            try:
                original = env.snapshot()
                p = planner.build(profile, env.probe())
                if p.errors:
                    outcomes["incompatible"] += 1
                    continue
                # Safety invariants: only declared removals, only declared paths.
                for a in p.actions:
                    if a["op"] == "remove":
                        self.assertLessEqual(set(a["packages"]), profile.remove, ctx)
                probe = env.probe()
                t = tx.apply(p, probe, env.backend(probe))
                declared = {x.lstrip("/") for x in profile.files} | {
                    f"etc/xdg/{f}" for (f, _, _) in profile.kde} | {planner.STATE_PATH.lstrip("/")}
                tree_before, tree_after = original[0], env.snapshot()[0]
                changed = {k for k in tree_before.keys() | tree_after.keys()
                           if tree_before.get(k) != tree_after.get(k)}
                strays = {k for k in changed - declared
                          if not any(d.startswith(k + "/") for d in declared)}
                self.assertEqual(strays, set(), "touched undeclared paths: " + ctx)
                again = planner.build(profile, env.probe())
                self.assertEqual(again.actions, [], "plan did not converge: " + ctx)
                tx.rollback(t, env.probe(), env.backend())
                self.assertEqual(env.snapshot(), original, "rollback not exact: " + ctx)
                outcomes["applied"] += 1
            finally:
                env.close()
        # Guard against a generator that silently stops exercising a path.
        self.assertTrue(all(n > 0 for n in outcomes.values()), outcomes)


# --------------------------------------------------------------------------
# Crash injection at every durable write


class CrashEverywhere(unittest.TestCase):
    def _plan(self, env):
        return planner.build(load_profile(MANIFESTS, "desktop"), env.probe(), {"lexe"})

    def _crash_apply_everywhere(self, backend_cls, uninstall=()):
        crash_points = 0
        for torn in (False, True):
            after = 0
            while True:
                env = Env()
                try:
                    if uninstall:
                        data = json.loads(env.state.read_text())
                        data["packages"] = sorted(set(data["packages"]) - set(uninstall))
                        env.state.write_text(json.dumps(data))
                    original = env.snapshot()
                    probe = env.probe()
                    crashed = False
                    with crashing_writes(after, torn):
                        try:
                            tx.apply(self._plan(env), probe, backend_cls(probe, env.state))
                        except Crash:
                            crashed = True
                    ctx = f"{backend_cls.__name__}: crash at write {after + 1} torn={torn}"
                    for t in tx.list_transactions(env.probe()):
                        probe = env.probe()
                        tx.rollback(t, probe, backend_cls(probe, env.state))
                    self.assertEqual(env.snapshot(), original, ctx)
                finally:
                    env.close()
                if not crashed:
                    break
                after += 1
                self.assertLess(after, 500, "apply never finished")
            crash_points += after
        self.assertGreater(crash_points, 10, "too few crash points were exercised")

    def test_crash_during_apply_at_every_write_rolls_back_exactly(self):
        self._crash_apply_everywhere(tx.FixtureBackend)

    def test_crash_with_dependencies_rolls_back_exactly(self):
        # kate pulls in dependencies; a crash right after dnf finishes must
        # not strand them just because the journal never saw the delta.
        self._crash_apply_everywhere(DepBackend, uninstall=["kate"])

    def test_crash_inside_dnf_transaction_rolls_back_exactly(self):
        """rpm commits a transaction package by package, dependencies first:
        a power cut inside dnf leaves only a prefix installed, and the
        requested package itself may be missing. Rollback must still remove
        every package that prefix added."""

        class PartialDnf(DepBackend):
            commit = 0

            def install(self, pkgs):
                extra = {d for p in pkgs for d in self.DEPS.get(p, []) + self.WEAK.get(p, [])}
                order = sorted(extra - set(pkgs)) + sorted(pkgs)
                tx.FixtureBackend.install(self, set(order[: self.commit]))
                raise Crash

        for commit in range(4):  # kate + libkate, libshared, codec: every proper prefix
            env = Env()
            try:
                data = json.loads(env.state.read_text())
                data["packages"] = sorted(set(data["packages"]) - {"kate", "libkate", "libshared", "codec"})
                env.state.write_text(json.dumps(data))
                original = env.snapshot()
                probe = env.probe()
                backend = PartialDnf(probe, env.state)
                backend.commit = commit
                with self.assertRaises(Crash):
                    tx.apply(self._plan(env), probe, backend)
                for t in tx.list_transactions(env.probe()):
                    probe = env.probe()
                    tx.rollback(t, probe, DepBackend(probe, env.state))
                self.assertEqual(env.snapshot(), original, f"crash after {commit} committed packages")
            finally:
                env.close()

    def test_revert_returns_to_original_despite_a_crash_at_every_write(self):
        """`ushaos revert` (back to plain Fedora) undoes two stacked
        transactions; a crash anywhere in it is repaired by running it again,
        and a finished revert has nothing left to do."""
        after = 0
        while True:
            env = Env()
            try:
                original = env.snapshot()
                probe = env.probe()
                plain = planner.build(load_profile(MANIFESTS, "desktop"), probe)
                tx.apply(plain, probe, env.backend(probe))
                probe = env.probe()
                tx.apply(self._plan(env), probe, env.backend(probe))  # adds the lexe feature
                self.assertEqual(len(tx.list_transactions(env.probe())), 2)
                crashed = False

                def revert():  # one probe per run: the fixture probe reads its state once
                    probe = env.probe()
                    return tx.revert(probe, env.backend(probe))

                with crashing_writes(after, torn=after % 2 == 1):
                    try:
                        revert()
                    except Crash:
                        crashed = True
                if crashed:
                    revert()
                self.assertEqual(env.snapshot(), original, f"revert crash at write {after + 1}")
                self.assertEqual(revert(), [])
            finally:
                env.close()
            if not crashed:
                break
            after += 1
            self.assertLess(after, 500)
        self.assertGreater(after, 3)

    def test_interrupted_rollback_resumes_to_exact_original(self):
        after = 0
        while True:
            env = Env()
            try:
                original = env.snapshot()
                probe = env.probe()
                t = tx.apply(self._plan(env), probe, env.backend(probe))
                crashed = False
                with crashing_writes(after, torn=after % 2 == 1):
                    try:
                        tx.rollback(t, env.probe(), env.backend())
                    except Crash:
                        crashed = True
                if crashed:
                    tx.rollback(t, env.probe(), env.backend())
                self.assertEqual(env.snapshot(), original, f"rollback crash at write {after + 1}")
                status = json.loads((t / "journal.json").read_text())["status"]
                self.assertEqual(status, "rolled-back")
            finally:
                env.close()
            if not crashed:
                break
            after += 1
            self.assertLess(after, 500)
        self.assertGreater(after, 3)


# --------------------------------------------------------------------------
# Hardware discovery

CAP = __import__("re").compile(r"^[a-z0-9]+(\.[a-z0-9-]+)+$")
HW_LINES = [
    "vendor_id\t: GenuineIntel", "vendor_id\t: AuthenticAMD", "flags\t\t: fpu vmx sse",
    "flags : svm", "flags:", "00:02.0 VGA compatible controller [0300]: Intel [8086:46a6]",
    "01:00.0 3D controller [0302]: NVIDIA [10de:25a0] (rev a1)",
    "03:00.0 Display controller [0380]: AMD [1002:73bf]", "00:1f.3 Audio device [0403]: Intel [8086:51c8]",
    "[0300]: [zzzz:0000]", "", "\u00b2", "\x00", "BAT0",
]


def hw_text(r):
    return "\n".join(r.choice(HW_LINES) + "".join(r.choice(NOISY + "\u00b2\u0663") for _ in range(r.randrange(3)))
                     for _ in range(r.randrange(6)))


class HardwareProperties(unittest.TestCase):
    def test_capabilities_total_and_well_formed(self):
        """Any probe output yields a sorted list of well-formed capability
        names; garbage never becomes a capability a manifest could match."""
        r = rng("hardware")
        noise = lambda: "".join(r.choice(NOISY + "\u00b2\u0663kvm0-9") for _ in range(r.randrange(6)))
        for case in range(800 * SCALE):
            raw = {
                "cpuinfo": hw_text(r), "lspci": hw_text(r),
                "chassis_type": r.choice(["3", "10", " 9\n", "", "\u0663", noise()]),
                "power_supplies": [r.choice(["BAT0", "AC", "ucsi-source-psy", "bat1", noise()])
                                   for _ in range(r.randrange(3))],
                "virt": r.choice(["none", "kvm", "oracle", "wsl", "", "kvm\n", noise()]),
                "max_user_namespaces": r.choice(["0", "63000", "", "-1", "\u00b2", "\u0663", noise()]),
            }
            for k in [k for k in raw if r.random() < 0.15]:
                del raw[k]  # probes may lack any input
            ctx = f"seed={SEED} case={case} raw={raw!r}"
            try:
                caps = capabilities(raw)
            except Exception as e:  # pragma: no cover
                self.fail(f"{type(e).__name__}: {e} {ctx}")
            self.assertEqual(caps, sorted(set(caps)), ctx)
            bad = [c for c in caps if not CAP.match(c)]
            self.assertEqual(bad, [], ctx)
            self.assertEqual(capabilities(dict(raw)), caps)




class PlannerProperties(unittest.TestCase):
    def test_plan_id_ignores_declaration_order(self):
        r = rng("order")
        tmp = Path(tempfile.mkdtemp())
        env = Env()
        try:
            for case in range(40 * SCALE):
                pkgs = r.sample(["htop", "kate", "ark", "powertop", "vim-enhanced", "git"], r.randrange(1, 6))
                kde = [{"file": "kdeglobals", "group": g, "key": k, "value": "1"}
                       for g, k in r.sample([("KDE", "a"), ("General", "b"), ("A/B", "c")], 3)]
                conds = [{"if": "chassis.portable", "install": ["powertop"]}, {"if": "gpu.intel", "install": ["intel-gpu-tools"]}]
                ids = set()
                for attempt in range(3):
                    r.shuffle(pkgs), r.shuffle(kde), r.shuffle(conds)
                    d = tmp / f"m{case}-{attempt}" / "profiles"
                    d.mkdir(parents=True)
                    (d / "p.toml").write_text(to_toml({
                        "schema": 1, "id": "p", "packages": {"install": pkgs},
                        "kde": kde, "conditional": conds}), encoding="utf-8")
                    ids.add(planner.build(load_profile(d.parent, "p"), env.probe()).id)
                self.assertEqual(len(ids), 1, f"seed={SEED} case={case}")
        finally:
            shutil.rmtree(tmp)
            env.close()

    def test_symlinks_and_directories_are_refused(self):
        env = Env()
        try:
            (env.root / "etc" / "realdir").mkdir(parents=True)
            target = env.root / "etc" / "linked"
            try:
                target.symlink_to(env.root / "etc" / "xdg" / "kdeglobals")
            except (OSError, NotImplementedError):
                target = None  # symlinks need privileges on some Windows hosts
            d = env.tmp / "m" / "profiles"
            d.mkdir(parents=True)
            files = [{"path": "/etc/realdir", "content": "x"}]
            if target:
                files.append({"path": "/etc/linked", "content": "x"})
            (d / "p.toml").write_text(to_toml({"schema": 1, "id": "p", "files": files}), encoding="utf-8")
            p = planner.build(load_profile(d.parent, "p"), env.probe())
            self.assertEqual(len(p.errors), len(files), p.errors)
            with self.assertRaises(tx.ApplyError):
                tx.apply(p, env.probe(), env.backend())
        finally:
            env.close()


if __name__ == "__main__":
    unittest.main()


class ParserProperties(unittest.TestCase):
    """Parsers of text UshaOS does not control (rpm -Va output, Fedora
    License tags) are total, and the SBOM's normal form is a fixed point."""

    ATOMS = ["MIT", "mit", "GPL-2.0-or-later", "BSD", "LGPLv2+", "LicenseRef-Callaway-LGPLv2+",
             "LicenseRef-Fedora-Public-Domain", "Qt-LGPL-exception-1.1", "AdditionRef-X", "ASL 2.0",
             "and", "OR", "with", "WITH", "(", ")", ",", "+", " ", "", "\t", "é"]

    IDS = ["MIT", "mit", "GPL-2.0-or-later", "BSD", "LGPLv2+", "BSD-3-Clause", "Qt-LGPL-exception-1.1",
           "LicenseRef-Callaway-LGPLv2+", "LicenseRef-Fedora-Public-Domain"]

    def _grammar(self, r, depth):
        """A well-formed expression, with Fedora's casing and identifier quirks."""
        if depth == 0 or r.random() < 0.3:
            t = r.choice(self.IDS)
            if r.random() < 0.2:
                t += f" {r.choice(['WITH', 'with'])} {r.choice(['Qt-LGPL-exception-1.1', 'AdditionRef-X', 'MIT'])}"
            return t
        op = r.choice(["AND", "OR", "and", "or"])
        inner = f"{self._grammar(r, depth - 1)} {op} {self._grammar(r, depth - 1)}"
        return f"({inner})" if r.random() < 0.5 else inner

    def test_rpm_va_parse_is_total(self):
        from ushaos.verify import classify, parse, report
        r = rng("rpm-va")
        pieces = ["S.5....T.", ".......T.", "missing", "..?......", "c", "g", "/usr/bin/x", "/etc/a b",
                  " ", "  ", "\n", "Unsatisfied", "\x00", "é", "SM5DLUGTP"]
        for _ in range(300 * SCALE):
            text = "".join(r.choice(pieces) for _ in range(r.randint(0, 30)))
            changes = parse(text)
            for c in changes:
                self.assertTrue(c.path.startswith("/"), (text, c))
            groups = classify(changes, {"/usr/bin/x"})
            self.assertEqual(sum(map(len, groups.values())), len(changes))
            report(groups)

    def test_sbom_normal_form_is_a_fixed_point(self):
        from tools.sbom import Known, normalise
        known = Known(["MIT", "GPL-2.0-or-later", "BSD-3-Clause"], ["Qt-LGPL-exception-1.1"])
        r = rng("spdx")
        valid = 0
        for _ in range(500 * SCALE):
            expr = (self._grammar(r, 3) if r.random() < 0.5
                    else " ".join(r.choice(self.ATOMS) for _ in range(r.randint(0, 9))))
            for k in (None, known):
                got = normalise(expr, k)
                if got is not None:
                    valid += 1
                    self.assertEqual(normalise(got[0], k), (got[0], {}), expr)
        self.assertGreater(valid, 400 * SCALE, "the generator must reach valid expressions")
