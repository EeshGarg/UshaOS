#!/bin/bash
# Boot-test aid, never shipped in the image: runs inside the disposable live VM
# (tools/boot-test.sh serves it over QEMU's user network). Turns on USHA VM
# through the normal journaled `ushaos apply`, defines a tiny guest and leaves
# it running, so the boot test can screenshot virt-manager (ADR 0010).
set -u
echo "VMDEMO-BEGIN"
sudo ushaos apply --enable vm --yes >/tmp/vm-apply.log 2>&1; rc=$?
echo "VMDEMO-APPLY-$rc"; tail -3 /tmp/vm-apply.log
[ "$rc" = 0 ] || { echo "VMDEMO-FAIL apply"; exit 1; }
img=$HOME/usha-guest.img
# A 512-byte guest: prints a line on its own screen through the BIOS, then halts.
python3 - "$img" <<'PY'
import sys
msg = b"USHA VM guest running on libvirt (ADR 0010)\0"
code = bytes([0x31, 0xC0, 0x8E, 0xD8, 0x31, 0xDB, 0xFC,  # xor ax,ax; mov ds,ax; xor bx,bx; cld
              0xBE, 0, 0,                                # mov si, msg (patched)
              0xAC, 0x84, 0xC0, 0x74, 0x06,              # next: lodsb; test al,al; jz done
              0xB4, 0x0E, 0xCD, 0x10,                    # mov ah,0x0e; int 0x10 (teletype)
              0xEB, 0xF5,                                # jmp next
              0xF4, 0xEB, 0xFD])                         # done: hlt; jmp done
addr = 0x7C00 + len(code)
code = code[:8] + addr.to_bytes(2, "little") + code[10:]
open(sys.argv[1], "wb").write((code + msg).ljust(510, b"\0") + b"\x55\xAA")
PY
# virsh comes with libvirt; virt-install is not part of the vm feature
# (measured: exit 127 in ISO 52046689195), and a virt-manager user never needs it.
type=qemu; [ -w /dev/kvm ] && type=kvm
cat >/tmp/usha-demo.xml <<XML
<domain type='$type'>
  <name>usha-demo</name>
  <memory unit='MiB'>128</memory>
  <vcpu>1</vcpu>
  <os><type arch='x86_64' machine='pc'>hvm</type><boot dev='hd'/></os>
  <devices>
    <disk type='file' device='disk'><driver name='qemu' type='raw'/>
      <source file='$img'/><target dev='hda' bus='ide'/></disk>
    <graphics type='vnc' autoport='yes'/>
    <video><model type='vga'/></video>
  </devices>
</domain>
XML
{ virsh --connect qemu:///session define /tmp/usha-demo.xml &&
  virsh --connect qemu:///session start usha-demo; } >/tmp/vm-install.log 2>&1; rc=$?
echo "VMDEMO-INSTALL-$rc ($type)"; tail -3 /tmp/vm-install.log
[ "$rc" = 0 ] || { echo "VMDEMO-FAIL install"; exit 1; }
virsh --connect qemu:///session domstate usha-demo
systemd-run --user --collect virt-manager --connect qemu:///session
echo "VMDEMO-READY"
