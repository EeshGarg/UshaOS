"""Device report: every PCI device, the kernel driver bound to it, and the ones
with none (backlog 30). Linux shows this only through lspci -k, and Windows'
Device Manager is the familiar answer to "why does this not work?".

Read-only. Names come from Fedora's hwdata (pci.ids); the sysfs root is a
parameter, so the logic is tested from a fixture tree.
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

PCI_IDS = Path("/usr/share/hwdata/pci.ids")

# PCI base classes (PCI Code and ID Assignment Specification, section 1).
CLASSES = {
    "00": "unclassified", "01": "storage", "02": "network", "03": "display",
    "04": "multimedia", "05": "memory", "06": "bridge", "07": "communication",
    "08": "system", "09": "input", "0a": "docking", "0b": "processor",
    "0c": "serial-bus", "0d": "wireless", "0e": "intelligent-io", "0f": "satellite",
    "10": "encryption", "11": "signal-processing", "12": "accelerator",
    "13": "instrumentation", "40": "coprocessor",
}
# Classes where a missing driver is expected or harmless (bridges, host memory).
QUIET = {"05", "06", "08"}


@dataclass(frozen=True)
class Device:
    slot: str
    kind: str
    vendor: str
    name: str
    driver: str | None
    class_code: str
    transport_only: bool = False  # e.g. virtio-pci bound, but no function driver on top

    @property
    def needs_attention(self) -> bool:
        return (self.driver is None or self.transport_only) and self.class_code[:2] not in QUIET


def parse_pci_ids(text: str) -> tuple[dict[str, str], dict[tuple[str, str], str]]:
    """Vendors and devices from pci.ids. Subsystem lines and the class section are skipped."""
    vendors: dict[str, str] = {}
    devices: dict[tuple[str, str], str] = {}
    vendor = None
    for line in text.splitlines():
        if not line or line.startswith("#"):
            continue
        if line.startswith("C "):  # the device-class section ends the vendor list
            break
        if line.startswith("\t\t"):
            continue
        if line.startswith("\t"):
            if vendor:
                did, _, name = line[1:].partition("  ")
                devices[(vendor, did.lower())] = name.strip()
            continue
        vid, _, name = line.partition("  ")
        vendor = vid.lower()
        vendors[vendor] = name.strip()
    return vendors, devices


def _read(path: Path) -> str:
    try:
        return path.read_text(encoding="ascii").strip()
    except OSError:
        return ""


def _driver(dev: Path) -> str | None:
    link = dev / "driver"
    return os.path.basename(os.readlink(link)) if link.is_symlink() else None


def scan(sysfs: Path = Path("/sys"), ids_text: str | None = None) -> list[Device]:
    if ids_text is None:
        try:
            ids_text = PCI_IDS.read_text(encoding="utf-8", errors="replace")
        except OSError:
            ids_text = ""
    vendors, names = parse_pci_ids(ids_text)
    root = sysfs / "bus" / "pci" / "devices"
    found = []
    for dev in sorted(root.iterdir()) if root.is_dir() else ():
        vid = _read(dev / "vendor").removeprefix("0x").lower()
        did = _read(dev / "device").removeprefix("0x").lower()
        cls = _read(dev / "class").removeprefix("0x").lower().rjust(6, "0")
        driver = _driver(dev)
        transport_only = False
        if driver == "virtio-pci":  # a transport: the function driver sits on its virtioN child
            funcs = sorted(f for c in dev.glob("virtio[0-9]*") if (f := _driver(c)))
            driver = "/".join([driver, *funcs]) if funcs else driver
            transport_only = not funcs  # in basic graphics mode virtio_gpu is not loaded
        found.append(Device(
            slot=dev.name,
            kind=CLASSES.get(cls[:2], "other"),
            vendor=vendors.get(vid, f"vendor {vid}"),
            name=names.get((vid, did), f"device {did}"),
            driver=driver,
            class_code=cls,
            transport_only=transport_only,
        ))
    return found


def report(devices: list[Device]) -> str:
    if not devices:
        return "no PCI devices found (is /sys mounted?)"
    lines = [f"{d.slot}  {d.kind:<13} {d.vendor} {d.name}  driver={d.driver or 'none'}"
             for d in devices]
    missing = [d for d in devices if d.needs_attention]
    if missing:
        lines.append("")
        for d in missing:
            hint = (" (no GPU driver: the desktop runs on the firmware framebuffer, as in basic graphics mode)"
                    if d.kind == "display" else "")
            what = "no function driver" if d.transport_only else "no driver"
            lines.append(f"{what}: {d.slot} {d.kind} {d.vendor} {d.name}{hint}")
    else:
        lines.append("every device that needs a driver has one")
    return "\n".join(lines)
