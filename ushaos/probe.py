"""System state discovery.

``LiveProbe`` reads a real Fedora system (read-only). ``FixtureProbe`` reads a
recorded ``state.json`` plus a fixture filesystem root, which is how all
development and CI runs: the development workstation is never inspected or
modified.
"""

from __future__ import annotations

import json
import os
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

    def protected_packages(self) -> set[str]:
        """Packages dnf refuses to remove (/etc/dnf/protected.d/*.conf)."""
        d = self.path("/etc/dnf/protected.d")
        names = set()
        for f in sorted(d.glob("*.conf")) if d.is_dir() else []:
            for line in f.read_text(encoding="utf-8", errors="replace").splitlines():
                line = line.split("#", 1)[0].strip()
                if line:
                    names.add(line)
        return names


    def requires(self, names: set[str]) -> set[str]:
        """Installed package names that the given packages directly require."""
        return set()

    def requires_closure(self, roots: set[str], within: set[str]) -> set[str]:
        """roots plus everything they (transitively) require, limited to `within`."""
        keep, frontier = set(roots), set(roots)
        while frontier:
            frontier = (self.requires(frontier) & within) - keep
            keep |= frontier
        return keep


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

    def requires(self, names):
        req = self.state.get("requires", {})
        return {d for n in names for d in req.get(n, [])}

    def save_packages(self, packages: set[str]) -> None:
        """Used by the fixture package backend to simulate dnf."""
        self.state["packages"] = sorted(packages)


def _stdout(cmd: list[str]) -> str:
    """stdout even on a non-zero exit (rpm -q reports misses that way)."""
    if not shutil.which(cmd[0]):
        return ""
    return subprocess.run(cmd, capture_output=True, text=True, check=False).stdout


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
        out = _run(["rpm", "-qa", "--queryformat", "%{NAME}\n"])
        return {line for line in out.splitlines() if line}

    def is_ostree(self):
        return self.path("/run/ostree-booted").exists()

    def requires(self, names):
        if not names:
            return set()
        caps = {c for c in _stdout(["rpm", "-q", "--qf", "[%{REQUIRENAME}\\n]", *sorted(names)]).splitlines()
                if c and not c.startswith(("rpmlib(", "("))}
        if not caps:
            return set()
        out = _stdout(["rpm", "-q", "--whatprovides", "--qf", "%{NAME}\\n", *sorted(caps)])
        return {line for line in out.splitlines() if line and " " not in line}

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
        }
