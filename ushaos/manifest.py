"""Declarative manifests and Chameleon profile layering.

A profile is a TOML file under ``manifests/profiles/``. It may ``extend`` other
profiles; layers are merged depth-first in declaration order, so a profile's own
settings override what it inherits. Only stdlib is used so the tool runs on a
stock Fedora install before anything else is present.
"""

from __future__ import annotations

import posixpath
import re
import tomllib
from dataclasses import dataclass, field
from pathlib import Path

from . import kconfig

SCHEMA_VERSION = 1
# RPM package names; the first character can never be "-", so a name can't be
# read as a dnf option.
PACKAGE_NAME = re.compile(r"^[A-Za-z0-9_+][A-Za-z0-9_.+-]*$")
MODE = re.compile(r"^[0-7]{3,4}$")
# KDE config names: kdeglobals, kwinrc, plasma-org.kde.plasma.desktop-appletsrc.
KDE_FILE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.+-]*$")
# os-release NAME: plain text that needs no escaping inside a double-quoted value.
IDENTITY_NAME = re.compile(r"^[A-Za-z0-9][A-Za-z0-9 ._+-]{0,39}$")
# UshaOS's own state and journals: a manifest must never be able to overwrite them.
RESERVED_DIR = "/var/lib/ushaos"


class ManifestError(ValueError):
    pass


@dataclass(frozen=True)
class FileSpec:
    path: str
    content: str
    mode: int = 0o644


@dataclass(frozen=True)
class KdeSetting:
    file: str            # e.g. "kdeglobals"; written under /etc/xdg (system defaults)
    group: str           # "General" or nested "A/B"
    key: str
    value: str


@dataclass(frozen=True)
class Conditional:
    capability: str
    install: tuple[str, ...] = ()
    files: tuple[FileSpec, ...] = ()
    flatpak: tuple[str, ...] = ()  # application IDs, installed system-wide from Flathub


@dataclass
class Profile:
    id: str
    layers: list[str] = field(default_factory=list)
    target_os: str = "fedora"
    target_variants: tuple[str, ...] = ("kde",)
    min_version: int = 0
    install: set[str] = field(default_factory=set)
    remove: set[str] = field(default_factory=set)
    files: dict[str, FileSpec] = field(default_factory=dict)
    kde: dict[tuple[str, str, str], KdeSetting] = field(default_factory=dict)
    conditionals: list[Conditional] = field(default_factory=list)
    features: set[str] = field(default_factory=set)  # opt-in, exposed as "feature.<name>"
    identity: str | None = None  # text name shown as the OS name (ADR 0012); ID stays Fedora's


# Reverse-DNS with at least three elements, as Flatpak requires; never an option.
FLATPAK_ID = re.compile(r"[A-Za-z][A-Za-z0-9_-]*(\.[A-Za-z_][A-Za-z0-9_-]*){2,}\Z")


def _file_spec(f: dict, where: str) -> FileSpec:
    path = f.get("path")
    if (not isinstance(path, str) or not path.startswith("/") or path.startswith("//")
            or posixpath.normpath(path) != path or path == "/" or "\0" in path or "\\" in path):
        raise ManifestError(f"{where}: path must be an absolute, normalized file path")
    if path == RESERVED_DIR or path.startswith(RESERVED_DIR + "/"):
        raise ManifestError(f"{where}: {RESERVED_DIR} is reserved for UshaOS state")
    if not isinstance(f.get("content"), str):
        raise ManifestError(f"{where}: content must be a string")
    return FileSpec(path, f["content"], _parse_mode(f.get("mode", "0644"), where))


def _str_list(raw, where: str) -> list[str]:
    if not isinstance(raw, list) or not all(isinstance(x, str) and x for x in raw):
        raise ManifestError(f"{where}: expected a list of non-empty strings")
    return raw


def _pkg_list(raw, where: str) -> list[str]:
    names = _str_list(raw, where)
    bad = [n for n in names if not PACKAGE_NAME.match(n)]
    if bad:
        raise ManifestError(f"{where}: invalid package names {bad}")
    return names


def _table(raw, where: str) -> dict:
    if not isinstance(raw, dict):
        raise ManifestError(f"{where}: expected a table")
    return raw


def _tables(raw, where: str) -> list[dict]:
    if not isinstance(raw, list) or not all(isinstance(x, dict) for x in raw):
        raise ManifestError(f"{where}: expected an array of tables")
    return raw


def _kde_scalar(raw, where: str) -> str:
    # KConfig spells booleans in lower case; str(True) would write "True".
    if isinstance(raw, bool):
        return "true" if raw else "false"
    if isinstance(raw, (str, int)):
        return str(raw)
    raise ManifestError(f"{where}: expected a string, integer or boolean")


def _parse_mode(raw, where: str) -> int:
    if isinstance(raw, str) and MODE.match(raw):
        return int(raw, 8)
    raise ManifestError(f"{where}: mode must be an octal string such as \"0644\"")


def _apply_layer(profile: Profile, data: dict, name: str) -> None:
    if data.get("schema") != SCHEMA_VERSION:
        raise ManifestError(f"{name}: unsupported schema {data.get('schema')!r}, expected {SCHEMA_VERSION}")
    known = {"schema", "id", "description", "extends", "target", "packages", "files", "kde", "conditional", "features",
             "identity"}
    unknown = set(data) - known
    if unknown:
        raise ManifestError(f"{name}: unknown keys {sorted(unknown)}")

    if "description" in data and not isinstance(data["description"], str):
        raise ManifestError(f"{name}.description: expected a string")
    target = _table(data.get("target", {}), f"{name}.target")
    if unknown := set(target) - {"os_id", "variant_id", "min_version"}:
        raise ManifestError(f"{name}.target: unknown keys {sorted(unknown)}")
    if "os_id" in target:
        if not isinstance(target["os_id"], str) or not target["os_id"]:
            raise ManifestError(f"{name}.target.os_id: expected a non-empty string")
        profile.target_os = target["os_id"]
    if "variant_id" in target:
        profile.target_variants = tuple(_str_list(target["variant_id"], f"{name}.target.variant_id"))
    if "min_version" in target:
        v = target["min_version"]
        if isinstance(v, bool) or not isinstance(v, int) or v < 0:
            raise ManifestError(f"{name}.target.min_version: expected a non-negative integer")
        profile.min_version = v

    pkgs = _table(data.get("packages", {}), f"{name}.packages")
    if unknown := set(pkgs) - {"install", "remove"}:
        raise ManifestError(f"{name}.packages: unknown keys {sorted(unknown)}")
    install = set(_pkg_list(pkgs.get("install", []), f"{name}.packages.install"))
    remove = set(_pkg_list(pkgs.get("remove", []), f"{name}.packages.remove"))
    if install & remove:
        raise ManifestError(f"{name}: packages both installed and removed: {sorted(install & remove)}")
    # A later layer can reverse an earlier one's decision.
    profile.install = (profile.install - remove) | install
    profile.remove = (profile.remove - install) | remove

    for i, f in enumerate(_tables(data.get("files", []), f"{name}.files")):
        spec = _file_spec(f, f"{name}.files[{i}]")
        profile.files[spec.path] = spec

    for i, k in enumerate(_tables(data.get("kde", []), f"{name}.kde")):
        where = f"{name}.kde[{i}]"
        try:
            s = KdeSetting(*(_kde_scalar(k[f], f"{where}.{f}") for f in ("file", "group", "key", "value")))
        except KeyError as e:
            raise ManifestError(f"{where}: missing {e.args[0]}") from None
        if not KDE_FILE.match(s.file):
            raise ManifestError(f"{where}: file must be a bare KDE config name")
        try:
            kconfig.validate(s.group, s.key, s.value)
        except ValueError as e:
            raise ManifestError(f"{where}: {e}") from None
        profile.kde[(s.file, s.group, s.key)] = s

    for i, c in enumerate(_tables(data.get("conditional", []), f"{name}.conditional")):
        where = f"{name}.conditional[{i}]"
        cap = c.get("if")
        if not isinstance(cap, str) or not cap:
            raise ManifestError(f"{where}: 'if' must name a capability")
        files = tuple(_file_spec(f, f"{where}.files[{j}]")
                      for j, f in enumerate(_tables(c.get("files", []), f"{where}.files")))
        apps = tuple(_str_list(c.get("flatpak", []), f"{where}.flatpak"))
        for app in apps:
            if not FLATPAK_ID.match(app):
                raise ManifestError(f"{where}.flatpak: {app!r} is not a Flatpak application ID")
        profile.conditionals.append(Conditional(cap, tuple(_pkg_list(c.get("install", []), where)), files, apps))

    ident = _table(data.get("identity", {}), f"{name}.identity")
    if unknown := set(ident) - {"name"}:
        raise ManifestError(f"{name}.identity: unknown keys {sorted(unknown)}")
    if "name" in ident:
        if not isinstance(ident["name"], str) or not IDENTITY_NAME.match(ident["name"]):
            raise ManifestError(f"{name}.identity.name: expected 1-40 letters, digits, spaces or ._+-")
        profile.identity = ident["name"]

    feats = _table(data.get("features", {}), f"{name}.features")
    if unknown := set(feats) - {"enable", "disable"}:
        raise ManifestError(f"{name}.features: unknown keys {sorted(unknown)}")
    profile.features = (profile.features - set(_str_list(feats.get("disable", []), f"{name}.features.disable"))) \
        | set(_str_list(feats.get("enable", []), f"{name}.features.enable"))

    profile.layers.append(name)


def load_profile(manifest_dir: Path, profile_id: str) -> Profile:
    profiles_dir = Path(manifest_dir) / "profiles"
    profile = Profile(id=profile_id)
    visiting: list[str] = []

    def visit(pid: str) -> None:
        if pid in profile.layers:
            return
        if pid in visiting:
            raise ManifestError(f"profile cycle: {' -> '.join(visiting + [pid])}")
        path = profiles_dir / f"{pid}.toml"
        if not path.is_file():
            raise ManifestError(f"profile not found: {pid}")
        try:
            with path.open("rb") as fh:
                data = tomllib.load(fh)
        except (tomllib.TOMLDecodeError, UnicodeDecodeError) as e:
            raise ManifestError(f"{path.name}: invalid TOML: {e}") from None
        if data.get("id") != pid:
            raise ManifestError(f"{path.name}: id {data.get('id')!r} does not match file name")
        visiting.append(pid)
        for parent in _str_list(data.get("extends", []), f"{pid}.extends"):
            visit(parent)
        visiting.pop()
        _apply_layer(profile, data, pid)

    visit(profile_id)
    # A whole-file declaration and KDE keys in the same file would rewrite each
    # other on every run, so the plan would never converge.
    for (kfile, _, _) in profile.kde:
        if f"/etc/xdg/{kfile}" in profile.files:
            raise ManifestError(f"/etc/xdg/{kfile} is declared both as a file and through kde settings")
    # A declared file inside another declared file's path can never be written.
    targets = sorted(set(profile.files) | {f"/etc/xdg/{kfile}" for (kfile, _, _) in profile.kde})
    for a, b in zip(targets, targets[1:]):
        if b.startswith(a + "/"):
            raise ManifestError(f"{b} is declared inside another declared file, {a}")
    return profile


def list_profiles(manifest_dir: Path) -> list[str]:
    return sorted(p.stem for p in (Path(manifest_dir) / "profiles").glob("*.toml"))
