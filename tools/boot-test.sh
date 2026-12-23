#!/bin/bash
# Boot the ISO in a throwaway QEMU VM under UEFI and wait for the in-image
# health check verdict on the serial console. Changes nothing on the host
# beyond its working directory.
#
#   tools/boot-test.sh <iso> <workdir> [secureboot]
set -euo pipefail
iso=$1; dir=$(mkdir -p "$2" && cd "$2" && pwd); mode=${3:-uefi}
case "$mode" in
	uefi)       code=/usr/share/OVMF/OVMF_CODE_4M.fd;    vars=/usr/share/OVMF/OVMF_VARS_4M.fd ;;
	secureboot) code=/usr/share/OVMF/OVMF_CODE_4M.ms.fd; vars=/usr/share/OVMF/OVMF_VARS_4M.ms.fd ;;
	*) echo "mode: uefi|secureboot" >&2; exit 2 ;;
esac
cp "$vars" "$dir/vars.fd"
serial=$dir/serial-$mode.log; : >"$serial"
accel=tcg; [ -w /dev/kvm ] && accel=kvm
qemu-system-x86_64 -machine q35,accel=$accel,smm=on -cpu max -smp 4 -m 6144 \
	-global driver=cfi.pflash01,property=secure,value=on \
	-drive if=pflash,format=raw,unit=0,readonly=on,file="$code" \
	-drive if=pflash,format=raw,unit=1,file="$dir/vars.fd" \
	-cdrom "$iso" -boot d -netdev user,id=n0 -device virtio-net-pci,netdev=n0 \
	-device virtio-vga -display none -serial file:"$serial" \
	-monitor unix:"$dir/mon.sock",server,nowait -daemonize -pidfile "$dir/qemu.pid"
echo "booting ($mode, $accel)"
verdict=
for _ in $(seq 1 300); do  # up to 25 minutes
	if grep -aq "USHAOS-HEALTH: result" "$serial"; then verdict=$(grep -a "USHAOS-HEALTH: result" "$serial" | tail -1); break; fi
	kill -0 "$(cat "$dir/qemu.pid")" 2>/dev/null || break
	sleep 5
done
echo "screendump $dir/screen-$mode.ppm" | socat - UNIX-CONNECT:"$dir/mon.sock" >/dev/null 2>&1 || true
sleep 2
kill "$(cat "$dir/qemu.pid")" 2>/dev/null || true
grep -a "USHAOS-HEALTH" "$serial" || true
echo "verdict: ${verdict:-none (timed out or VM exited)}"
[[ "$verdict" == *"result PASS"* ]]
