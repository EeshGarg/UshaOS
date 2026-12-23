"""Assemble the UshaOS KIWI description on top of the pinned Fedora one.

Stdlib only. Upstream files are changed only by exact, counted edits, so a
change upstream fails the build loudly instead of being silently ignored.

  python3 tools/image.py lock <dotted.key>
  python3 tools/image.py packages [--enable FEATURE ...]
  python3 tools/image.py assemble <fedora-descriptions-dir> <lexe-stage-dir>
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path
from xml.sax.saxutils import quoteattr

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))

from ushaos.manifest import load_profile  # noqa: E402

LOCK = REPO / "image" / "upstream.lock.json"
# UshaOS adds to Fedora's own KDE live profile instead of defining a new one:
# upstream config.sh configures the live session by matching profile names
# ("KDE", "Live", "Desktop"), and the ISO label generator knows this name.
PROFILE = "KDE-Desktop-Live"
FEATURES = ("lexe",)
# Image-only packages: the tool's own runtime, and .LEXE's runtime libraries
# (the .LEXE binaries themselves come from the pinned build, not from RPMs).
IMAGE_PACKAGES = ("python3", "gtk3", "libsodium", "bubblewrap", "mokutil", "generic-logos")
# Fedora's trademark guidelines: a remix replaces Fedora's logos and does not
# present itself as Fedora. Nothing in the descriptions names fedora-logos;
# it only satisfies the virtual system-logos, which generic-logos provides.
# (KIWI <ignore> cannot be used: with excludes, KIWI 11.1.31 passes dnf5
# plugin flags that dnf5 rejects.)


def lock() -> dict:
    return json.loads(LOCK.read_text(encoding="utf-8"))


def packages(features=FEATURES) -> list[str]:
    """What the image must contain for the desktop profile to plan empty:
    unconditional packages plus those of enabled features. Hardware
    conditionals are left to the real machine."""
    profile = load_profile(REPO / "manifests", "desktop")
    caps = {f"feature.{f}" for f in set(features) | profile.features}
    want = set(profile.install) | set(IMAGE_PACKAGES)
    for c in profile.conditionals:
        if c.capability in caps:
            want.update(c.install)
    return sorted(want - profile.remove)


def profile_xml(features=FEATURES) -> str:
    if lock()["base_profile"] != PROFILE:
        raise SystemExit("upstream.lock.json base_profile must match tools/image.py PROFILE")
    pkgs = "".join(f"\t\t<package name={quoteattr(p)}/>\n" for p in packages(features))
    return (
        "<image>\n\t<!-- UshaOS layer (a Fedora Remix) on Fedora's KDE live profile -->\n"
        f"\t<packages type=\"image\" patternType=\"plusRecommended\" profiles=\"{PROFILE}\">\n"
        f"{pkgs}\t</packages>\n</image>\n"
    )


def _edit(path: Path, old: str, new: str, count: int = 1) -> None:
    text = path.read_text(encoding="utf-8")
    found = text.count(old)
    if found != count:
        raise SystemExit(f"{path.name}: expected {count} occurrence(s) of {old!r}, found {found}; "
                         "upstream changed, update tools/image.py")
    path.write_text(text.replace(old, new), encoding="utf-8")


def assemble(desc: Path, lexe_stage: Path) -> None:
    desc, lexe_stage = Path(desc), Path(lexe_stage)
    # 1. Top-level description: Fedora's, renamed, plus the UshaOS layer.
    top = desc / "UshaOS.kiwi"
    shutil.copyfile(desc / "Fedora.kiwi", top)
    _edit(top, '<image schemaversion="7.4" name="Fedora">', '<image schemaversion="7.4" name="UshaOS">')
    _edit(top, '\t<packages type="bootstrap">', '\t<include from="this://./ushaos/ushaos.xml"/>\n\t<packages type="bootstrap">')
    (desc / "ushaos").mkdir(exist_ok=True)
    (desc / "ushaos" / "ushaos.xml").write_text(profile_xml(), encoding="utf-8")
    # 2. x86_64 live ISO: serial console for VM verification, own publisher.
    live = desc / "components" / "liveinstall.xml"
    _edit(live, 'publisher="Fedora Project"', 'publisher="UshaOS"', count=_count(live, 'publisher="Fedora Project"'))
    text = live.read_text(encoding="utf-8")
    x86 = text.index('arch="x86_64"')
    cut = text.index('kernelcmdline="quiet rhgb"', x86)
    live.write_text(text[:cut] + 'kernelcmdline="quiet rhgb console=ttyS0,115200 console=tty0"'
                    + text[cut + len('kernelcmdline="quiet rhgb"'):], encoding="utf-8")
    # 3. Overlay: the tool, its manifests, units and the .LEXE runtime build.
    root = desc / "root"
    shutil.copytree(REPO / "image" / "overlay", root, dirs_exist_ok=True)
    lib = root / "usr" / "lib" / "ushaos"
    shutil.copytree(REPO / "ushaos", lib / "ushaos", dirs_exist_ok=True,
                    ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copytree(REPO / "manifests", lib / "manifests", dirs_exist_ok=True)
    shutil.copytree(lexe_stage, root, dirs_exist_ok=True)
    # Helper executables live in /usr/libexec (SELinux bin_t), so services
    # running them get Fedora's unconfined service domain, as intended.
    for exe in ("usr/bin/ushaos", "usr/libexec/ushaos/image-config.sh", "usr/libexec/ushaos/healthcheck.sh"):
        (root / exe).chmod(0o755)
    # 4. Hook UshaOS's configuration into the image's config.sh, before its final exit.
    hook = ('\n# UshaOS layer\nif [[ "$kiwi_profiles" == *"' + PROFILE + '"* ]]; then\n'
            '\t/usr/libexec/ushaos/image-config.sh\nfi\n\nexit 0\n')
    cfg = desc / "config.sh"
    text = cfg.read_text(encoding="utf-8")
    if not text.endswith("\nexit 0\n"):
        raise SystemExit("config.sh: no final 'exit 0'; upstream changed, update tools/image.py")
    cfg.write_text(text[: -len("exit 0\n")] + hook.lstrip("\n"), encoding="utf-8")


def _count(path: Path, s: str) -> int:
    n = path.read_text(encoding="utf-8").count(s)
    if n == 0:
        raise SystemExit(f"{path.name}: {s!r} not found; upstream changed")
    return n


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("lock").add_argument("key")
    sub.add_parser("packages")
    a = sub.add_parser("assemble")
    a.add_argument("desc")
    a.add_argument("lexe_stage")
    args = ap.parse_args(argv)
    if args.cmd == "lock":
        v = lock()
        for k in args.key.split("."):
            v = v[k]
        print(v)
    elif args.cmd == "packages":
        print("\n".join(packages()))
    else:
        assemble(Path(args.desc), Path(args.lexe_stage))
    return 0


if __name__ == "__main__":
    sys.exit(main())
