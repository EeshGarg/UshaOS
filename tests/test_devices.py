"""`ushaos devices` (backlog 30, 52): drivers per device from a fixture sysfs tree."""

import os
import tempfile
import unittest
from pathlib import Path

from ushaos.devices import Device, parse_pci_ids, report, scan

IDS = """# pci.ids excerpt
10de  NVIDIA Corporation
\t2504  GA106 [GeForce RTX 3060 Lite Hash Rate]
\t\t1462 397d  RTX 3060 subsystem
8086  Intel Corporation
\t7a60  Raptor Lake USB 3.2 Gen 2x2 XHCI Host Controller
\t7a3d  Raptor Lake PCI Express Root Port
C 03  Display controller
\t00  VGA compatible controller
"""


class PciIdsTests(unittest.TestCase):
    def test_vendors_devices_and_skipped_sections(self):
        vendors, devices = parse_pci_ids(IDS)
        self.assertEqual(vendors, {"10de": "NVIDIA Corporation", "8086": "Intel Corporation"})
        self.assertEqual(devices[("10de", "2504")], "GA106 [GeForce RTX 3060 Lite Hash Rate]")
        self.assertNotIn(("10de", "1462"), devices)  # subsystem line
        self.assertNotIn("c", vendors)  # class section


class ReportTests(unittest.TestCase):
    """needs_attention and report() need no sysfs, so they run on every platform."""

    def dev(self, slot, cls, driver, **kw):
        kind = "display" if cls.startswith("03") else "network" if cls.startswith("02") else "bridge"
        return Device(slot, kind, "Vendor", "Thing", driver, cls, **kw)

    def test_attention_follows_driver_transport_and_quiet_classes(self):
        bound = self.dev("a", "020000", "e1000e")
        self.assertFalse(bound.transport_only)
        cases = [(bound, False),
                 (self.dev("b", "020000", None), True),
                 (self.dev("c", "060400", None), False),  # bridge: quiet class
                 (self.dev("d", "030000", "virtio-pci", transport_only=True), True),
                 (self.dev("e", "060400", "virtio-pci", transport_only=True), False)]
        self.assertEqual([d.needs_attention for d, _ in cases], [want for _, want in cases])

    def test_report_lines_hints_and_empty_tree(self):
        text = report([self.dev("a", "020000", None), self.dev("b", "030000", "virtio-pci", transport_only=True)])
        self.assertIn("a  network       Vendor Thing  driver=none", text)
        self.assertIn("no driver: a network Vendor Thing\n", text + "\n")  # no GPU hint on a NIC
        self.assertIn("no function driver: b display Vendor Thing (no GPU driver", text)
        self.assertIn("every device that needs a driver has one", report([self.dev("a", "020000", "e1000e")]))


@unittest.skipIf(os.name == "nt", "PCI slot names contain colons, which Windows paths refuse")
class ScanTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.sys = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def add(self, slot, vendor, device, cls, driver=None):
        d = self.sys / "bus" / "pci" / "devices" / slot
        d.mkdir(parents=True)
        for name, value in (("vendor", vendor), ("device", device), ("class", cls)):
            (d / name).write_text(value + "\n", encoding="ascii")
        if driver:
            target = self.sys / "bus" / "pci" / "drivers" / driver
            target.mkdir(parents=True, exist_ok=True)
            try:
                os.symlink(target, d / "driver", target_is_directory=True)
            except OSError:
                self.skipTest("symlinks unavailable on this platform")

    def test_missing_gpu_driver_is_flagged_with_the_fallback_hint(self):
        self.add("0000:00:14.0", "0x8086", "0x7a60", "0x0c0330", driver="xhci_hcd")
        self.add("0000:00:1c.0", "0x8086", "0x7a3d", "0x060400")  # bridge: no driver is normal
        self.add("0000:01:00.0", "0x10de", "0x2504", "0x030000")  # GPU without a driver
        found = scan(self.sys, IDS)
        self.assertEqual([d.driver for d in found], ["xhci_hcd", None, None])
        self.assertEqual([d.needs_attention for d in found], [False, False, True])
        text = report(found)
        self.assertIn("0000:00:14.0  serial-bus", text)
        self.assertIn("no driver: 0000:01:00.0 display NVIDIA Corporation GA106", text)
        self.assertIn("firmware framebuffer", text)
        self.assertNotIn("no driver: 0000:00:1c.0", text)

    def test_virtio_devices_name_their_function_driver(self):
        self.add("0000:00:02.0", "0x1af4", "0x1050", "0x030000", driver="virtio-pci")
        child = self.sys / "bus" / "pci" / "devices" / "0000:00:02.0" / "virtio1"
        child.mkdir()
        target = self.sys / "bus" / "virtio" / "drivers" / "virtio_gpu"
        target.mkdir(parents=True)
        os.symlink(target, child / "driver", target_is_directory=True)
        [d] = scan(self.sys, "")
        self.assertEqual(d.driver, "virtio-pci/virtio_gpu")
        self.assertFalse(d.needs_attention)

    def test_virtio_transport_without_function_driver_is_flagged(self):
        # Seen in basic graphics mode: nomodeset keeps virtio_gpu from binding.
        self.add("0000:00:02.0", "0x1af4", "0x1050", "0x030000", driver="virtio-pci")
        [d] = scan(self.sys, "")
        self.assertTrue(d.needs_attention)
        self.assertIn("no function driver: 0000:00:02.0 display", report([d]))
        self.assertIn("firmware framebuffer", report([d]))

    def test_unknown_ids_and_empty_systems_are_explicit(self):
        self.add("0000:02:00.0", "0x1234", "0xabcd", "0x028000", driver="mystery")
        self.assertIn("vendor 1234 device abcd  driver=mystery", report(scan(self.sys, "")))
        self.assertIn("every device that needs a driver has one", report(scan(self.sys, "")))


class VmbusTests(unittest.TestCase):
    """GUID directory names have no colons, so these also run on Windows."""

    NIC = ("f8615163-df3e-46c5-913f-f2d2f965ed0e", "11111111-0000-0000-0000-000000000001")
    VIDEO = ("da0a7802-e377-4aac-8e77-0558eb1073f8", "22222222-0000-0000-0000-000000000002")

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.sys = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def add(self, ids, driver=None):
        cls, instance = ids
        d = self.sys / "bus" / "vmbus" / "devices" / instance
        d.mkdir(parents=True)
        (d / "class_id").write_text("{%s}\n" % cls, encoding="ascii")  # the kernel's format
        (d / "device_id").write_text("{%s}\n" % instance, encoding="ascii")
        if driver:
            target = self.sys / "bus" / "vmbus" / "drivers" / driver
            target.mkdir(parents=True, exist_ok=True)
            try:
                os.symlink(target, d / "driver", target_is_directory=True)
            except OSError:
                self.skipTest("symlinks unavailable on this platform")

    def test_vmbus_only_machine_lists_its_devices(self):
        self.add(self.NIC, driver="hv_netvsc")
        [d] = scan(self.sys, "")
        self.assertFalse(d.needs_attention)
        self.assertIn(f"{self.NIC[1]}  network       Hyper-V synthetic network adapter  "
                      f"driver=hv_netvsc  vmbus class={self.NIC[0]}", report([d], self.sys))

    def test_vmbus_device_without_driver_is_flagged(self):
        self.add(self.VIDEO)
        # An unknown class whose GUID starts like a quiet PCI class (06, bridge).
        self.add(("06000000-0000-0000-0000-000000000000", "33333333-0000-0000-0000-000000000003"))
        found = scan(self.sys, "")
        self.assertEqual([d.needs_attention for d in found], [True, True])
        text = report(found, self.sys)
        self.assertIn(f"no driver: {self.VIDEO[1]} display Hyper-V synthetic video (no GPU driver", text)
        self.assertIn("Hyper-V unknown device", text)

    def test_empty_message_blames_sys_only_when_there_is_no_bus_directory(self):
        self.assertEqual(report(scan(self.sys, ""), self.sys), "no PCI or VMBus devices found (is /sys mounted?)")
        (self.sys / "bus").mkdir()
        self.assertEqual(report(scan(self.sys, ""), self.sys), "no PCI or VMBus devices found")


@unittest.skipIf(os.name == "nt", "PCI slot names contain colons, which Windows paths refuse")
class MixedBusTests(unittest.TestCase):
    setUp, tearDown = VmbusTests.setUp, VmbusTests.tearDown

    def test_pci_and_vmbus_devices_are_both_listed(self):
        ScanTests.add(self, "0000:01:00.0", "0x10de", "0x2504", "0x030000")
        VmbusTests.add(self, VmbusTests.NIC)
        found = scan(self.sys, IDS)
        self.assertEqual([d.bus for d in found], ["pci", "vmbus"])
        text = report(found, self.sys)
        self.assertIn("no driver: 0000:01:00.0 display NVIDIA", text)
        self.assertIn(f"no driver: {VmbusTests.NIC[1]} network Hyper-V", text)


if __name__ == "__main__":
    unittest.main()
