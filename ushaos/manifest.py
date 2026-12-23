"""Declarative manifests and Chameleon profile layering.

A profile is a TOML file under ``manifests/profiles/``. It may ``extend`` other
profiles; layers are merged depth-first in declaration order, so a profile's own
settings override what it inherits. Only stdlib is used so the tool runs on a
stock Fedora install before anything else is present.
"""

from __future__ import annotations

import re
import tomllib
from dataclasses import dataclass, field
from pathlib import Path

SCHEMA_VERSION = 1
# RPM package names; the first character can never be "-", so a name can't be
# read as a dnf option.
PACKAGE_NAME = re.compile(r"^[A-Za-z0-9_+][A-Za-z0-9_.+-]*$")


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


def _parse_mode(raw, where: str) -> int:
    if isinstance(raw, str) and raw.isdigit():
        return int(raw, 8)
    raise ManifestError(f"{where}: mode must be an octal string such as \"0644\"")


def _apply_layer(profile: Profile, data: dict, name: str) -> None:
    if data.get("schema") != SCHEMA_VERSION:
        raise ManifestError(f"{name}: unsupported schema {data.get('schema')!r}, expected {SCHEMA_VERSION}")
    known = {"schema", "id", "description", "extends", "target", "packages", "files", "kde", "conditional", "features"}
    unknown = set(data) - known
    if unknown:
        raise ManifestError(f"{name}: unknown keys {sorted(unknown)}")

    target = data.get("target", {})
    if "os_id" in target:
        profile.target_os = target["os_id"]
    if "variant_id" in target:
        profile.target_variants = tuple(_str_list(target["variant_id"], f"{name}.target.variant_id"))
    if "min_version" in target:
        profile.min_version = int(target["min_version"])

    pkgs = data.get("packages", {})
    install = set(_pkg_list(pkgs.get("install", []), f"{name}.packages.install"))
    remove = set(_pkg_list(pkgs.get("remove", []), f"{name}.packages.remove"))
    if install & remove:
        raise ManifestError(f"{name}: packages both installed and removed: {sorted(install & remove)}")
    # A later layer can reverse an earlier one's decision.
    profile.install = (profile.install - remove) | install
    profile.remove = (profile.remove - install) | remove

    for i, f in enumerate(data.get("files", [])):
        where = f"{name}.files[{i}]"
        path = f.get("path")
        if not isinstance(path, str) or not path.startswith("/") or ".." in Path(path).parts:
            raise ManifestError(f"{where}: path must be absolute without '..'")
        if not isinstance(f.get("content"), str):
            raise ManifestError(f"{where}: content must be a string")
        profile.files[path] = FileSpec(path, f["content"], _parse_mode(f.get("mode", "0644"), where))

    for i, k in enumerate(data.get("kde", [])):
        where = f"{name}.kde[{i}]"
        try:
            s = KdeSetting(str(k["file"]), str(k["group"]), str(k["key"]), str(k["value"]))
        except KeyError as e:
            raise ManifestError(f"{where}: missing {e.args[0]}") from None
        if "/" in s.file or not s.file:
            raise ManifestError(f"{where}: file must be a bare KDE config name")
        profile.kde[(s.file, s.group, s.key)] = s

    for i, c in enumerate(data.get("conditional", [])):
        where = f"{name}.conditional[{i}]"
        cap = c.get("if")
        if not isinstance(cap, str) or not cap:
            raise ManifestError(f"{where}: 'if' must name a capability")
        profile.conditionals.append(Conditional(cap, tuple(_pkg_list(c.get("install", []), where))))

    feats = data.get("features", {})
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
        with path.open("rb") as fh:
            data = tomllib.load(fh)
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
    return profile


def list_profiles(manifest_dir: Path) -> list[str]:
    return sorted(p.stem for p in (Path(manifest_dir) / "profiles").glob("*.toml"))
