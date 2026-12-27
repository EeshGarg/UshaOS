#!/bin/bash
# Backlog 40: boot the aarch64 ISO under UEFI (AAVMF) and wait for the in-image
# health check verdict on the serial console. The free arm64 runner has no
# KVM, so this usually runs under TCG emulation: it measures how long the
# boot takes, and is report-only until that time is known to be practical.
# Changes nothing on the host beyond its working directory.
#
#   tools/boot-test-arm64.sh <iso> <workdir> [minutes to wait, default 150] [uefi|secureboot]
# secureboot uses the firmware build with Microsoft's keys enrolled, which
# Fedora's shim is signed for.
set -euo pipefail
iso=$1; dir=$(mkdir -p "$2" && cd "$2" && pwd); wait_min=${3:-150}; mode=${4:-uefi}
case "$mode" in
	uefi)       code=/usr/share/AAVMF/AAVMF_CODE.fd;    vars=/usr/share/AAVMF/AAVMF_VARS.fd ;;
	secureboot) code=/usr/share/AAVMF/AAVMF_CODE.ms.fd; vars=/usr/share/AAVMF/AAVMF_VARS.ms.fd ;;
	*) echo "mode: uefi|secureboot" >&2; exit 2 ;;
esac
cp "$vars" "$dir/vars-$mode.fd"
serial=$dir/serial-arm64-$mode.log; : >"$serial"
accel=tcg; cpu=max,pauth-impdef=on  # cheaper pointer authentication under TCG
[ -w /dev/kvm ] && { accel=kvm; cpu=host; }
qemu-system-aarch64 -machine virt,accel=$accel -cpu $cpu -smp 4 -m 6144 \
	-drive if=pflash,format=raw,unit=0,readonly=on,file="$code" \
	-drive if=pflash,format=raw,unit=1,file="$dir/vars-$mode.fd" \
	-device virtio-scsi-pci,id=scsi0 \
	-drive if=none,id=cd0,media=cdrom,readonly=on,file="$iso" -device scsi-cd,drive=cd0,bootindex=0 \
	-netdev user,id=n0 -device virtio-net-pci,netdev=n0 \
	-device virtio-gpu-pci -device qemu-xhci -device usb-kbd -device usb-tablet -display none \
	-serial file:"$serial" \
	-monitor unix:"$dir/mon-$mode.sock",server,nowait -daemonize -pidfile "$dir/qemu-$mode.pid"
start=$(date +%s)
echo "booting (aarch64 $mode, $accel), waiting up to $wait_min minutes"
verdict=
while [ $(( $(date +%s) - start )) -lt $(( wait_min * 60 )) ]; do
	if grep -aq "USHAOS-HEALTH: result" "$serial"; then verdict=$(grep -a "USHAOS-HEALTH: result" "$serial" | tail -1); break; fi
	kill -0 "$(cat "$dir/qemu-$mode.pid")" 2>/dev/null || { echo "the VM exited"; break; }
	sleep 30
	# Progress every 10 minutes: the last console line shows where a slow boot is.
	el=$(( $(date +%s) - start ))
	[ $(( el % 600 )) -lt 30 ] && echo "$(( el / 60 )) min: $(tr -d '\000' <"$serial" | grep -av '^\s*$' | tail -1 | cut -c1-150)"
done
elapsed=$(( $(date +%s) - start ))
echo "screendump $dir/screen-arm64-$mode.ppm" | socat - UNIX-CONNECT:"$dir/mon-$mode.sock" >/dev/null 2>&1 || true
sleep 2
kill "$(cat "$dir/qemu-$mode.pid")" 2>/dev/null || true
grep -a "USHAOS-HEALTH" "$serial" || { echo "--- last console output"; tr -d '\000' <"$serial" | tail -60; }
echo "verdict ($mode): ${verdict:-none} after $(( elapsed / 60 )) min $(( elapsed % 60 )) s ($accel)"
[[ "$verdict" == *"result PASS"* ]]
# A pass without Secure Boot actually on would prove nothing in this mode.
[ "$mode" != secureboot ] || grep -aq "secure-boot ok SecureBoot enabled" "$serial" \
	|| { echo "secure boot was not enabled in the guest" >&2; exit 1; }
