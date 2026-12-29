"""Device report: every PCI and Hyper-V VMBus device, the kernel driver bound to
it, and the ones with none (backlog 30, 52). Linux shows this only through lspci -k, and Windows'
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

# VMBus class GUIDs, from the Linux kernel's include/linux/hyperv.h (HV_*_GUID).
# Hyper-V's synthetic devices are on VMBus, and a Gen 2 VM may have no PCI bus.
VMBUS_CLASSES = {
    "f8615163-df3e-46c5-913f-f2d2f965ed0e": ("network", "synthetic network adapter"),
    "8c2eaf3d-32a7-4b09-ab99-bd1f1c86b501": ("network", "NetworkDirect (RDMA)"),
    "32412632-86cb-44a2-9b5c-50d1417354f5": ("storage", "synthetic IDE controller"),
    "ba6163d9-04a1-4d29-b605-72e2ffb1dc7f": ("storage", "synthetic SCSI controller"),
    "2f9bcc4a-0069-4af3-b76b-6fd0be528cda": ("storage", "synthetic Fibre Channel adapter"),
    "da0a7802-e377-4aac-8e77-0558eb1073f8": ("display", "synthetic video"),
    "f912ad6d-2b17-48ea-bd65-f927a61c7684": ("input", "synthetic keyboard"),
    "cfa8b69e-5b4a-4cc0-b98b-8ba1a1f3f95a": ("input", "synthetic mouse"),
    "44c4f61d-4444-4400-9d52-802e27ede19f": ("bridge", "PCI Express pass-through"),
    "525074dc-8985-46e2-8057-a307dc18a502": ("memory", "dynamic memory"),
    "0e0b6031-5213-4934-818b-38d90ced39db": ("system", "guest shutdown service"),
    "9527e630-d0ae-497b-adce-e80ab0175caf": ("system", "time synchronization service"),
    "57164f39-9115-4e78-ab55-382f3bd5422d": ("system", "heartbeat service"),
    "a9a0f4e7-5a45-4d96-b827-8a841e8c03e6": ("system", "key-value exchange service"),
    "35fa2e29-ea23-4236-96ae-3a6ebacba440": ("system", "backup (VSS) service"),
    "34d14be3-dee4-41c8-9ae7-6b174977c192": ("system", "guest file copy service"),
}


@dataclass(frozen=True)
class Device:
    slot: str
    kind: str
    vendor: str
    name: str
    driver: str | None
    class_code: str
    transport_only: bool = False  # e.g. virtio-pci bound, but no function driver on top
    bus: str = "pci"  # on "vmbus", slot is the instance GUID and class_code the class GUID

    @property
    def needs_attention(self) -> bool:
        quiet = self.bus == "pci" and self.class_code[:2] in QUIET  # a GUID's prefix means nothing
        return (self.driver is None or self.transport_only) and not quiet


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
    return found + _scan_vmbus(sysfs)


def _scan_vmbus(sysfs: Path) -> list[Device]:
    root = sysfs / "bus" / "vmbus" / "devices"
    found = []
    for dev in sorted(root.iterdir()) if root.is_dir() else ():
        cls = _read(dev / "class_id").strip("{}").lower()
        kind, name = VMBUS_CLASSES.get(cls, ("other", "unknown device"))
        found.append(Device(
            slot=_read(dev / "device_id").strip("{}").lower() or dev.name,
            kind=kind,
            vendor="Hyper-V",
            name=name,
            driver=_driver(dev),
            class_code=cls,
            bus="vmbus",
        ))
    return found


def report(devices: list[Device], sysfs: Path = Path("/sys")) -> str:
    if not devices:
        hint = "" if (sysfs / "bus").is_dir() else " (is /sys mounted?)"
        return "no PCI or VMBus devices found" + hint
    lines = [f"{d.slot}  {d.kind:<13} {d.vendor} {d.name}  driver={d.driver or 'none'}"
             + (f"  vmbus class={d.class_code or 'unknown'}" if d.bus == "vmbus" else "")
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
