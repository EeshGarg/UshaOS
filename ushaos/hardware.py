"""Hardware capability discovery.

Pure functions over raw inputs (cpuinfo text, ``lspci -nn`` text, DMI chassis
type, power-supply names, ``systemd-detect-virt`` output) so every rule is
testable from fixtures without touching real hardware.
"""

from __future__ import annotations

import re

# SMBIOS chassis types that indicate a portable machine (DMTF DSP0134 7.4.1).
PORTABLE_CHASSIS = {"8", "9", "10", "11", "14", "30", "31", "32"}

# PCI vendor IDs for display controllers (class 03xx).
GPU_VENDORS = {"8086": "intel", "1002": "amd", "10de": "nvidia"}

_LSPCI_DISPLAY = re.compile(r"\[03[0-9a-f]{2}\]:.*\[([0-9a-f]{4}):[0-9a-f]{4}\]", re.I)


def capabilities(raw: dict) -> list[str]:
    caps: set[str] = set()

    cpuinfo = raw.get("cpuinfo", "")
    if "GenuineIntel" in cpuinfo:
        caps.add("cpu.vendor.intel")
    elif "AuthenticAMD" in cpuinfo:
        caps.add("cpu.vendor.amd")
    flags = re.search(r"^flags\s*:\s*(.*)$", cpuinfo, re.M)
    if flags:
        f = set(flags.group(1).split())
        if f & {"vmx", "svm"}:
            caps.add("cpu.virtualization")

    for line in raw.get("lspci", "").splitlines():
        m = _LSPCI_DISPLAY.search(line)
        if m and m.group(1).lower() in GPU_VENDORS:
            caps.add(f"gpu.{GPU_VENDORS[m.group(1).lower()]}")

    supplies = raw.get("power_supplies", [])
    if any(s.upper().startswith("BAT") for s in supplies):
        caps.add("power.battery")
    if str(raw.get("chassis_type", "")).strip() in PORTABLE_CHASSIS or "power.battery" in caps:
        caps.add("chassis.portable")

    # ASCII digits only: str.isdigit() accepts "²", which int() rejects.
    userns = str(raw.get("max_user_namespaces", "")).strip()
    if re.fullmatch(r"[0-9]+", userns) and int(userns) > 0:
        caps.add("kernel.userns")

    # systemd-detect-virt prints a lower-case identifier; anything else is
    # not trusted to become a capability name.
    virt = str(raw.get("virt", "none")).strip()
    if virt != "none" and re.fullmatch(r"[a-z0-9][a-z0-9-]*", virt):
        caps.add("virt.guest")
        caps.add(f"virt.{virt}")

    return sorted(caps)
