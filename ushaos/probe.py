"""System state discovery.

``LiveProbe`` reads a real Fedora system (read-only). ``FixtureProbe`` reads a
recorded ``state.json`` plus a fixture filesystem root, which is how all
development and CI runs: the development workstation is never inspected or
modified.
"""

from __future__ import annotations

import json
import os
import platform
import shutil
import subprocess
from pathlib import Path


def parse_os_release(text: str) -> dict[str, str]:
    out = {}
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        out[k] = v.strip().strip('"').strip("'")
    return out


class Probe:
    root: Path

    def os_release(self) -> dict[str, str]: ...
    def installed_packages(self) -> set[str]: ...
    def is_ostree(self) -> bool: ...
    def hardware_raw(self) -> dict: ...

    def path(self, abs_path: str) -> Path:
        return self.root / abs_path.lstrip("/")

    def read_file(self, abs_path: str) -> bytes | None:
        p = self.path(abs_path)
        return p.read_bytes() if p.is_file() else None


class FixtureProbe(Probe):
    """state.json keys: os_release (text), packages (list), ostree (bool), hardware (dict)."""

    def __init__(self, state_file: Path, root: Path):
        self.state = json.loads(Path(state_file).read_text(encoding="utf-8"))
        self.root = Path(root)

    def os_release(self):
        return parse_os_release(self.state.get("os_release", ""))

    def installed_packages(self):
        return set(self.state.get("packages", []))

    def is_ostree(self):
        return bool(self.state.get("ostree", False))

    def hardware_raw(self):
        return self.state.get("hardware", {})

    def save_packages(self, packages: set[str]) -> None:
        """Used by the fixture package backend to simulate dnf."""
        self.state["packages"] = sorted(packages)


def _run(cmd: list[str]) -> str:
    if not shutil.which(cmd[0]):
        return ""
    r = subprocess.run(cmd, capture_output=True, text=True, check=False)
    return r.stdout if r.returncode == 0 else ""


class LiveProbe(Probe):
    def __init__(self, root: Path = Path("/")):
        self.root = Path(root)

    def os_release(self):
        data = self.read_file("/etc/os-release") or self.read_file("/usr/lib/os-release") or b""
        return parse_os_release(data.decode("utf-8", "replace"))

    def installed_packages(self):
        # Every package by NAME, and also as NAME.ARCH when its architecture is
        # foreign (glibc.i686 beside glibc). A multilib copy pulled in as a
        # dependency then shows in the before/after delta, and rollback removes
        # it: dnf accepts NAME.ARCH as a package spec.
        # Imported signing keys are all named gpg-pubkey: each is also reported
        # as gpg-pubkey-VERSION-RELEASE, so a key a repository brought in shows
        # in the delta too.
        out = _run(["rpm", "-qa", "--queryformat", "%{NAME} %{ARCH} %{VERSION}-%{RELEASE}\n"])
        native = {platform.machine(), "noarch", "(none)"}
        pkgs = set()
        for line in out.splitlines():
            name, arch, vr = (line.split(" ") + ["", ""])[:3]
            if name:
                pkgs.add(name)
                if arch and arch not in native:
                    pkgs.add(f"{name}.{arch}")
                if name == "gpg-pubkey" and vr:
                    pkgs.add(f"gpg-pubkey-{vr}")
        # System-wide Flatpaks share the package set under a "flatpak:" prefix:
        # applications by ID, runtimes by ref, so runtimes an app pulled in are
        # in the delta and rollback removes them too.
        apps = _run(["flatpak", "list", "--system", "--app", "--columns=application"])
        runtimes = _run(["flatpak", "list", "--system", "--runtime", "--columns=ref"])
        pkgs.update(f"flatpak:{x.strip()}" for x in (apps + runtimes).splitlines() if x.strip())
        return pkgs

    def is_ostree(self):
        return self.path("/run/ostree-booted").exists()

    def hardware_raw(self):
        def txt(p):
            b = self.read_file(p)
            return b.decode("utf-8", "replace") if b else ""
        ps = self.path("/sys/class/power_supply")
        return {
            "cpuinfo": txt("/proc/cpuinfo"),
            "lspci": _run(["lspci", "-nn"]),
            "chassis_type": txt("/sys/class/dmi/id/chassis_type").strip(),
            "power_supplies": sorted(os.listdir(ps)) if ps.is_dir() else [],
            "virt": _run(["systemd-detect-virt"]).strip() or "none",
            "max_user_namespaces": txt("/proc/sys/user/max_user_namespaces").strip(),
        }
