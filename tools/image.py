"""Assemble the UshaOS KIWI description on top of the pinned Fedora one.

Stdlib only. Upstream files are changed only by exact, counted edits, so a
change upstream fails the build loudly instead of being silently ignored.

  python3 tools/image.py lock <dotted.key>
  python3 tools/image.py packages [--enable FEATURE ...]
  python3 tools/image.py assemble <fedora-descriptions-dir> <lexe-stage-dir>
  python3 tools/image.py rootfs-manifest <root-dir> <out.tsv.gz>
  python3 tools/image.py rootfs-diff <a.tsv.gz> <b.tsv.gz>
"""

from __future__ import annotations

import argparse
import configparser
import gzip
import hashlib
import json
import os
import platform
import stat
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
FEATURES = ("lexe", "vm")  # USHA VM ships in the image (owner, 2026-12-27; ADR 0010)
# Editions (ADR 0013) are profiles. Each builds its own live ISO on the same
# Fedora live base; USHAOS_EDITION picks one (default: the flagship desktop).
EDITIONS = ("desktop", "server", "network", "absolute", "minima", "embedded")
EDITION_FILE = "usr/lib/ushaos/image-edition"


def edition() -> str:
    e = os.environ.get("USHAOS_EDITION", "desktop")
    if e not in EDITIONS:
        raise SystemExit(f"USHAOS_EDITION={e!r}: choose one of {', '.join(EDITIONS)}")
    return e


def offered(profile) -> set[str]:
    from ushaos.plan import FEATURE_REQUIRES
    return set(FEATURE_REQUIRES) | {c.capability[len("feature."):] for c in profile.conditionals
                                    if c.capability.startswith("feature.")}


def image_features(profile) -> tuple[str, ...]:
    """The image's enabled features: FEATURES where the edition offers them,
    plus the edition's own defaults."""
    return tuple(sorted((set(FEATURES) & offered(profile)) | set(profile.features)))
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


def packages(features=None, profile_id=None) -> list[str]:
    """What the image must contain for the edition's profile to plan empty:
    unconditional packages plus those of enabled features. Hardware
    conditionals are left to the real machine."""
    profile = load_profile(REPO / "manifests", profile_id or edition())
    if features is None:
        features = image_features(profile)
    caps = {f"feature.{f}" for f in set(features) | profile.features}
    want = set(profile.install) | set(IMAGE_PACKAGES)
    for c in profile.conditionals:
        if c.capability in caps:
            want.update(c.install)
    return sorted(want - profile.remove)


def feature_repos(features=None, profile_id=None, arch=None) -> list[tuple[str, str, list[str]]]:
    """(alias, baseurl, [armored key, ...]) for every dnf repository an enabled
    feature writes, such as Brave Origin's (ADR 0019: bundled). The image build
    installs from it with the same pinned keys the feature installs, so the
    image and `ushaos apply` trust exactly the same signers."""
    profile = load_profile(REPO / "manifests", profile_id or edition())
    if features is None:
        features = image_features(profile)
    caps = {f"feature.{f}" for f in set(features) | profile.features}
    arch = arch or platform.machine()  # the build is native (tools/build-iso.sh)
    repos = []
    for c in profile.conditionals:
        if c.capability not in caps:
            continue
        files = {f.path: f.content for f in c.files}
        for path, text in sorted(files.items()):
            if not (path.startswith("/etc/yum.repos.d/") and path.endswith(".repo")):
                continue
            cfg = configparser.ConfigParser(interpolation=None)
            cfg.read_string(text)
            for alias in cfg.sections():
                sec = cfg[alias]
                key = sec.get("gpgkey", "")
                if not key.startswith("file://") or key[len("file://"):] not in files:
                    raise SystemExit(f"{path} [{alias}]: gpgkey must be a file the same feature pins")
                blocks = files[key[len("file://"):]].split("-----END PGP PUBLIC KEY BLOCK-----")
                keys = [b.strip() + "\n-----END PGP PUBLIC KEY BLOCK-----\n" for b in blocks if b.strip()]
                repos.append((alias, sec["baseurl"].replace("$basearch", arch), keys))
    return repos


def profile_xml(features=None, keydir: Path | None = None) -> str:
    """The UshaOS layer. With keydir, feature repositories (feature_repos)
    are added and their keys written there for KIWI to import."""
    if lock()["base_profile"] != PROFILE:
        raise SystemExit("upstream.lock.json base_profile must match tools/image.py PROFILE")
    pkgs = "".join(f"\t\t<package name={quoteattr(p)}/>\n" for p in packages(features))
    repos = ""
    for alias, url, keys in feature_repos(features) if keydir else ():
        signing = ""
        for n, key in enumerate(keys, 1):
            kf = Path(keydir) / f"{alias}-{n}.asc"
            kf.write_text(key, encoding="ascii")
            signing += f"\t\t\t<signing key={quoteattr(kf.resolve().as_uri())}/>\n"
        repos += (f"\t<repository type=\"rpm-md\" alias={quoteattr('ushaos-' + alias)} imageinclude=\"false\""
                  f" package_gpgcheck=\"true\" profiles=\"{PROFILE}\">\n"
                  f"\t\t<source path={quoteattr(url)}>\n{signing}\t\t</source>\n\t</repository>\n")
    return (
        "<image>\n\t<!-- UshaOS layer (a Fedora Remix) on Fedora's KDE live profile -->\n"
        f"{repos}\t<packages type=\"image\" patternType=\"plusRecommended\" profiles=\"{PROFILE}\">\n"
        f"{pkgs}\t</packages>\n</image>\n"
    )


EROFS_COMPRESSION = "zstd,level=3"  # ADR 0018: 4.3x faster decompression than Fedora's "lzma,level=6"; None restores it


def _edit(path: Path, old: str, new: str, count: int = 1) -> None:
    text = path.read_text(encoding="utf-8")
    found = text.count(old)
    if found != count:
        raise SystemExit(f"{path.name}: expected {count} occurrence(s) of {old!r}, found {found}; "
                         "upstream changed, update tools/image.py")
    path.write_text(text.replace(old, new), encoding="utf-8")


def match_dir_modes(overlay: Path, host: Path = Path("/")) -> list[str]:
    """Give each overlay directory the mode the same directory has on `host`.

    KIWI copies the overlay over the image root, directory modes included, so
    an overlay `usr/bin` made by a checkout (0755) replaced the 0555 that
    Fedora's filesystem package sets, and `ushaos verify` reported it. The
    build runs in a container of the target Fedora release, whose own tree
    carries the right modes. Directories the host lacks are left alone."""
    changed = []
    for d in sorted(p for p in overlay.rglob("*") if p.is_dir() and not p.is_symlink()):
        rel = d.relative_to(overlay)
        ref = host / rel
        if ref.is_dir() and not ref.is_symlink():
            want = stat.S_IMODE(ref.stat().st_mode)
            if stat.S_IMODE(d.stat().st_mode) != want:
                d.chmod(want)
                changed.append(f"{rel.as_posix()} {want:o}")
    return changed


def assemble(desc: Path, lexe_stage: Path) -> None:
    desc, lexe_stage = Path(desc), Path(lexe_stage)
    # 1. Top-level description: Fedora's, renamed, plus the UshaOS layer.
    top = desc / "UshaOS.kiwi"
    shutil.copyfile(desc / "Fedora.kiwi", top)
    _edit(top, '<image schemaversion="7.4" name="Fedora">', '<image schemaversion="7.4" name="UshaOS">')
    _edit(top, '\t<packages type="bootstrap">', '\t<include from="this://./ushaos/ushaos.xml"/>\n\t<packages type="bootstrap">')
    (desc / "ushaos").mkdir(exist_ok=True)
    (desc / "ushaos" / "ushaos.xml").write_text(profile_xml(keydir=desc / "ushaos"), encoding="utf-8")
    # 2. x86_64 live ISO: serial console for VM verification, own publisher.
    live = desc / "components" / "liveinstall.xml"
    _edit(live, 'publisher="Fedora Project"', 'publisher="UshaOS"', count=_count(live, 'publisher="Fedora Project"'))
    text = live.read_text(encoding="utf-8")
    x86 = text.index('arch="x86_64"')
    cut = text.index('kernelcmdline="quiet rhgb"', x86)
    live.write_text(text[:cut] + 'kernelcmdline="quiet rhgb console=ttyS0,115200 console=tty0"'
                    + text[cut + len('kernelcmdline="quiet rhgb"'):], encoding="utf-8")
    # Live root compression (backlog 56). Fedora builds the EROFS root with
    # lzma; the install copies it file by file, so decompression may bound the
    # copy (first timed install: ~30 MB/s). None keeps Fedora's choice; a value
    # replaces it, measured with the timed install before it is kept.
    if EROFS_COMPRESSION:
        _edit(live, "lzma,level=6", EROFS_COMPRESSION, count=_count(live, "lzma,level=6") or 1)
    # 3. Overlay: the tool, its manifests, units and the .LEXE runtime build.
    root = desc / "root"
    shutil.copytree(REPO / "image" / "overlay", root, dirs_exist_ok=True)
    lib = root / "usr" / "lib" / "ushaos"
    shutil.copytree(REPO / "ushaos", lib / "ushaos", dirs_exist_ok=True,
                    ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copytree(REPO / "manifests", lib / "manifests", dirs_exist_ok=True)
    # image-config.sh and the health check read the edition from here.
    prof = load_profile(REPO / "manifests", edition())
    (root / EDITION_FILE).write_text(
        f"profile={prof.id}\nfeatures={' '.join(image_features(prof))}\n"
        f"offered={' '.join(sorted(offered(prof)))}\n", encoding="utf-8")
    shutil.copytree(lexe_stage, root, dirs_exist_ok=True)
    # Helper executables live in /usr/libexec (SELinux bin_t), so services
    # running them get Fedora's unconfined service domain, as intended.
    for exe in ("usr/bin/ushaos", "usr/libexec/ushaos/image-config.sh", "usr/libexec/ushaos/healthcheck.sh",
                "usr/libexec/ushaos/start-label"):
        (root / exe).chmod(0o755)
    for line in match_dir_modes(root):
        print(f"overlay directory mode set from the build host: {line}")
    # 4. Hook UshaOS's configuration into the image's config.sh, before its final exit.
    # KIWI does not pass the build environment into the chroot: a reproducible
    # build's SOURCE_DATE_EPOCH is written into the hook itself.
    epoch = os.environ.get("SOURCE_DATE_EPOCH", "")
    env = f"SOURCE_DATE_EPOCH={epoch} " if epoch.isascii() and epoch.isdigit() else ""
    hook = ('\n# UshaOS layer\nif [[ "$kiwi_profiles" == *"' + PROFILE + '"* ]]; then\n'
            f'\t{env}/usr/libexec/ushaos/image-config.sh\nfi\n\nexit 0\n')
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


def rootfs_manifest(root: Path, out: Path) -> int:
    """One line per entry: path, type, mode, size, mtime, sha256 (files) or
    target (links). Sorted, so two builds can be compared line by line."""
    rows = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames.sort()
        for name in dirnames + filenames:
            p = Path(dirpath, name)
            st = p.lstat()
            rel = p.relative_to(root).as_posix()
            if stat.S_ISREG(st.st_mode):
                h = hashlib.sha256()
                with open(p, "rb") as fh:
                    for chunk in iter(lambda: fh.read(1 << 20), b""):
                        h.update(chunk)
                kind, digest = "f", h.hexdigest()
            elif stat.S_ISLNK(st.st_mode):
                kind, digest = "l", os.readlink(p)
            elif stat.S_ISDIR(st.st_mode):
                kind, digest = "d", "-"
            else:
                kind, digest = "o", "-"
            rows.append("\t".join((rel, kind, f"{stat.S_IMODE(st.st_mode):o}",
                                   str(st.st_size if kind == "f" else 0), str(int(st.st_mtime)), digest)))
    rows.sort()
    with gzip.open(out, "wt", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(rows) + "\n")
    return len(rows)


def _read_manifest(path: Path) -> dict[str, tuple[str, ...]]:
    with gzip.open(path, "rt", encoding="utf-8") as fh:
        return {f[0]: tuple(f[1:]) for f in (line.rstrip("\n").split("\t") for line in fh) if f[0]}


def rootfs_diff(a: Path, b: Path) -> dict[str, list[str]]:
    """Classify differences: entries only on one side, content (type, hash or
    link target), mode, and mtime-only differences."""
    ma, mb = _read_manifest(a), _read_manifest(b)
    out: dict[str, list[str]] = {"only_a": sorted(ma.keys() - mb.keys()),
                                 "only_b": sorted(mb.keys() - ma.keys()),
                                 "content": [], "mode": [], "mtime_only": []}
    for k in sorted(ma.keys() & mb.keys()):
        (ka, mode_a, size_a, mt_a, h_a), (kb, mode_b, size_b, mt_b, h_b) = ma[k], mb[k]
        if (ka, size_a, h_a) != (kb, size_b, h_b):
            out["content"].append(k)
        elif mode_a != mode_b:
            out["mode"].append(k)
        elif mt_a != mt_b:
            out["mtime_only"].append(k)
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("lock").add_argument("key")
    sub.add_parser("packages")
    a = sub.add_parser("assemble")
    a.add_argument("desc")
    a.add_argument("lexe_stage")
    m = sub.add_parser("rootfs-manifest")
    m.add_argument("root")
    m.add_argument("out")
    d = sub.add_parser("rootfs-diff")
    d.add_argument("a")
    d.add_argument("b")
    d.add_argument("--show", type=int, default=40, help="paths listed per category")
    args = ap.parse_args(argv)
    if args.cmd == "lock":
        v = lock()
        for k in args.key.split("."):
            v = v[k]
        print(v)
    elif args.cmd == "packages":
        print("\n".join(packages()))
    elif args.cmd == "rootfs-manifest":
        print(f"{rootfs_manifest(Path(args.root), Path(args.out))} entries")
    elif args.cmd == "rootfs-diff":
        for cat, paths in rootfs_diff(Path(args.a), Path(args.b)).items():
            print(f"{cat}: {len(paths)}")
            for p in paths[: args.show]:
                print(f"  {p}")
    else:
        assemble(Path(args.desc), Path(args.lexe_stage))
    return 0


if __name__ == "__main__":
    sys.exit(main())
