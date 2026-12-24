#!/usr/bin/env bash
# USHA VM guest check (ADR 0010), for a DISPOSABLE VM or container after the
# `vm` feature is applied. Boots a 512-byte guest under the installed QEMU/KVM:
# firmware loads it, it writes a marker to the guest serial port and halts.
# Proves the installed hypervisor runs guest code; needs no download or disk image.
set -euo pipefail
qemu=""
for c in /usr/libexec/qemu-kvm qemu-system-x86_64; do command -v "$c" >/dev/null && { qemu="$c"; break; }; done
[[ -n "$qemu" ]] || { echo "FAIL: no QEMU installed (is the vm feature applied?)" >&2; exit 1; }
accel=tcg; [[ -w /dev/kvm ]] && accel=kvm
img="$(mktemp)"; trap 'rm -f "$img"' EXIT
python3 - "$img" <<'PY'
import sys
msg = b"USHA-GUEST-OK\r\n\0"
code = bytes([
    0xFA,                    # cli
    0x31, 0xC0,              # xor ax, ax
    0x8E, 0xD8,              # mov ds, ax
    0xFC,                    # cld
    0xBA, 0xF8, 0x03,        # mov dx, 0x3f8 (COM1)
    0xBE, 0, 0,              # mov si, msg (patched below)
    0xAC,                    # next: lodsb
    0x84, 0xC0,              # test al, al
    0x74, 0x03,              # jz done
    0xEE,                    # out dx, al
    0xEB, 0xF8,              # jmp next
    0xF4,                    # done: hlt
    0xEB, 0xFD,              # jmp done
])
addr = 0x7C00 + len(code)
code = code[:10] + addr.to_bytes(2, "little") + code[12:]
sector = (code + msg).ljust(510, b"\0") + b"\x55\xAA"
assert len(sector) == 512
open(sys.argv[1], "wb").write(sector)
PY
echo "guest: $qemu accel=$accel"
out="$(timeout 20 "$qemu" -machine q35,accel="$accel" -m 64 -display none -no-reboot \
  -serial stdio -monitor none -drive file="$img",format=raw,if=ide 2>&1 || true)"
if grep -q "USHA-GUEST-OK" <<<"$out"; then echo "PASS: guest booted under $accel"
else printf '%s\n' "$out" | tail -20; echo "FAIL: guest did not boot" >&2; exit 1; fi
