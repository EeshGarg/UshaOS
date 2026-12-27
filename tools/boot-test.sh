#!/bin/bash
# Boot the ISO in a throwaway QEMU VM under UEFI and wait for the in-image
# health check verdict on the serial console. Changes nothing on the host
# beyond its working directory.
#
#   tools/boot-test.sh <iso> <workdir> [uefi|secureboot|basicgfx]
# USHAOS_BOOT_MEM (MiB, default 6144) sizes the guest, e.g. 3072 in a 4 GiB VM.
# basicgfx boots the ISO's own kernel and initrd with the boot menu's
# "basic graphics mode" command line (nomodeset): the fallback for GPUs whose
# default driver fails. It must reach the same health-check PASS.
set -euo pipefail
iso=$1; dir=$(mkdir -p "$2" && cd "$2" && pwd); mode=${3:-uefi}
extra=()
case "$mode" in
	uefi)       code=/usr/share/OVMF/OVMF_CODE_4M.fd;    vars=/usr/share/OVMF/OVMF_VARS_4M.fd ;;
	secureboot) code=/usr/share/OVMF/OVMF_CODE_4M.ms.fd; vars=/usr/share/OVMF/OVMF_VARS_4M.ms.fd ;;
	basicgfx)   code=/usr/share/OVMF/OVMF_CODE_4M.fd;    vars=/usr/share/OVMF/OVMF_VARS_4M.fd
		xorriso -osirrox on -indev "$iso" -extract /boot/grub2/grub.cfg "$dir/grub.cfg" \
			-extract /boot/x86_64/loader/linux "$dir/linux" -extract /boot/x86_64/loader/initrd "$dir/initrd" >/dev/null 2>&1
		# The menu entry's own command line, with ${basicgfx} as the menu sets it.
		cmdline=$(sed -n '/basic graphics mode/,/initrd/s/^[[:space:]]*linux ([^)]*)[^ ]* //p' "$dir/grub.cfg" | head -1)
		cmdline=${cmdline/'${basicgfx}'/nomodeset}
		case "$cmdline" in *nomodeset*) ;; *) echo "no basic graphics entry in the boot menu" >&2; exit 1 ;; esac
		echo "basic graphics command line: $cmdline"
		extra=(-kernel "$dir/linux" -initrd "$dir/initrd" -append "$cmdline") ;;
	*) echo "mode: uefi|secureboot|basicgfx" >&2; exit 2 ;;
esac
cp "$vars" "$dir/vars.fd"
serial=$dir/serial-$mode.log; : >"$serial"
accel=tcg; [ -w /dev/kvm ] && accel=kvm
qemu-system-x86_64 -machine q35,accel=$accel,smm=on -cpu max -smp 4 -m "${USHAOS_BOOT_MEM:-6144}" \
	-global driver=cfi.pflash01,property=secure,value=on \
	-drive if=pflash,format=raw,unit=0,readonly=on,file="$code" \
	-drive if=pflash,format=raw,unit=1,file="$dir/vars.fd" \
	-cdrom "$iso" -boot d "${extra[@]}" -netdev user,id=n0 -device virtio-net-pci,netdev=n0 \
	-device virtio-vga -display none \
	-chardev socket,id=ser0,path="$dir/serial-$mode.sock",server=on,wait=off,logfile="$serial" \
	-serial chardev:ser0 \
	-monitor unix:"$dir/mon.sock",server,nowait -daemonize -pidfile "$dir/qemu.pid"
echo "booting ($mode, $accel)"
type_serial() { printf '%s\r' "$1" | socat - UNIX-CONNECT:"$dir/serial-$mode.sock" >/dev/null 2>&1 || true; sleep "${2:-3}"; }
diagnose() { # no verdict: log in as the live user (no password) and dump state to the serial log
	echo "no verdict yet: collecting diagnostics over the serial console"
	type_serial "" 2; type_serial liveuser 8
	for c in "systemctl get-default" "systemctl is-system-running" "systemctl --failed --no-pager" \
		"systemctl status ushaos-healthcheck --no-pager -l" \
		"sudo journalctl -b -u ushaos-healthcheck --no-pager | tail -40" \
		"systemctl is-enabled ushaos-healthcheck; systemctl --global is-enabled lexe-integrate" \
		"cat /etc/ushaos/release; ushaos history; ushaos plan" "loginctl list-sessions --no-legend" \
		"systemctl status display-manager --no-pager -l | tail -20" "sudo journalctl -b -p err --no-pager | tail -40"; do
		type_serial "echo '### $c'; $c" 6
	done
}
verdict=
for i in $(seq 1 240); do  # up to 20 minutes
	if grep -aq "USHAOS-HEALTH: result" "$serial"; then verdict=$(grep -a "USHAOS-HEALTH: result" "$serial" | tail -1); break; fi
	kill -0 "$(cat "$dir/qemu.pid")" 2>/dev/null || break
	[ "$i" = 144 ] && diagnose  # 12 minutes
	sleep 5
done
# Wake the display first: after the health check the screen may be blanked.
for cmd in "sendkey shift" "mouse_move 40 40"; do
	echo "$cmd" | socat - UNIX-CONNECT:"$dir/mon.sock" >/dev/null 2>&1 || true
done
sleep 10  # first wake showed only a cursor on black: give Plasma time to repaint
echo "screendump $dir/screen-$mode.ppm" | socat - UNIX-CONNECT:"$dir/mon.sock" >/dev/null 2>&1 || true
sleep 2
# The live session auto-locks when idle, and a slow boot can reach the lock
# screen before this point (Secure Boot run 51724047178): keys would go to the
# locker. Log in on the serial console and unlock first (the live user has no
# password; this changes only the test VM).
type_serial "" 2; type_serial liveuser 8
type_serial "sudo loginctl unlock-sessions" 4
# Usha key test: Usha+A, then I must start the AI launcher (it logs each launch).
for cmd in "sendkey meta_l-a" "sendkey i"; do
	echo "$cmd" | socat - UNIX-CONNECT:"$dir/mon.sock" >/dev/null 2>&1 || true; sleep 1
done
sleep 8
echo "screendump $dir/screen-$mode-ai.ppm" | socat - UNIX-CONNECT:"$dir/mon.sock" >/dev/null 2>&1 || true
type_serial "echo KEYTEST-\$(sudo journalctl -b -t ushaos-ai --no-pager -o cat | grep -c 'ushaos-ai: launched')" 6
keytest=$( { grep -ao 'KEYTEST-[0-9]*' "$serial" || true; } | tail -1 | cut -d- -f2)
echo "usha-key test: ${keytest:-unknown} launch(es) logged (expected >= 1)"
# Devices and Drivers (backlog 30): open it on the session display, capture it, and
# check its dialog is running. Reported, not a gate.
# Started by the user's service manager, which holds the Plasma session's environment
# (a serial-console shell has a tty session, so Qt would not pick Wayland).
type_serial "systemd-run --user -q -u ushaos-devtest ushaos-devices" 2
sleep 8
echo "screendump $dir/screen-$mode-devices.ppm" | socat - UNIX-CONNECT:"$dir/mon.sock" >/dev/null 2>&1 || true
type_serial "echo DEVTEST-\$(pgrep -fc 'kdialog --title Devices and Drivers')" 4
devtest=$( { grep -ao 'DEVTEST-[0-9]*' "$serial" || true; } | tail -1 | cut -d- -f2)
echo "devices app: ${devtest:-unknown} dialog(s) running (screen-$mode-devices.png)"
if [ "${devtest:-0}" = 0 ]; then  # why: the unit's own log
	type_serial "journalctl --user -u ushaos-devtest --no-pager -o cat | tail -8 | sed 's/^/DEVLOG: /'" 4
	{ grep -a '^DEVLOG: ' "$serial" | tail -8; } || true
fi
# Usha+Tab must open the Overview (Windows: Win+Tab opens Task View). Reported, not a gate.
echo "sendkey esc" | socat - UNIX-CONNECT:"$dir/mon.sock" >/dev/null 2>&1 || true; sleep 1
echo "sendkey meta_l-tab" | socat - UNIX-CONNECT:"$dir/mon.sock" >/dev/null 2>&1 || true; sleep 3
echo "screendump $dir/screen-$mode-ushatab.ppm" | socat - UNIX-CONNECT:"$dir/mon.sock" >/dev/null 2>&1 || true
type_serial "echo TABTEST-\$(busctl --user get-property org.kde.KWin /Effects org.kde.kwin.Effects activeEffects 2>&1 | tr ' ' '\\n' | grep -cx '\"overview\"')" 4
echo "usha-tab test: overview active (1 = yes) = $( { grep -ao 'TABTEST-[^ ]*' "$serial" || true; } | tail -1 | cut -d- -f2-) (screen-$mode-ushatab.png)"
echo "sendkey esc" | socat - UNIX-CONNECT:"$dir/mon.sock" >/dev/null 2>&1 || true
# Usha+T opens KWin's tile editor, its snap layouts (Windows: Win+Z). Upstream, unchanged; reported.
sleep 1; echo "sendkey meta_l-t" | socat - UNIX-CONNECT:"$dir/mon.sock" >/dev/null 2>&1 || true; sleep 3
echo "screendump $dir/screen-$mode-ushat.ppm" | socat - UNIX-CONNECT:"$dir/mon.sock" >/dev/null 2>&1 || true
type_serial "echo TILETEST-\$(busctl --user get-property org.kde.KWin /Effects org.kde.kwin.Effects activeEffects 2>&1 | tr ' ' '\\n' | grep -cx '\"tileseditor\"')" 4
echo "usha-t test: tile editor active (1 = yes) = $( { grep -ao 'TILETEST-[^ ]*' "$serial" || true; } | tail -1 | cut -d- -f2-) (screen-$mode-ushat.png)"
echo "sendkey esc" | socat - UNIX-CONNECT:"$dir/mon.sock" >/dev/null 2>&1 || true
# Ctrl+Shift+Esc opens System Monitor (Windows: Task Manager). Reported.
sleep 1; echo "sendkey ctrl-shift-esc" | socat - UNIX-CONNECT:"$dir/mon.sock" >/dev/null 2>&1 || true; sleep 6
echo "screendump $dir/screen-$mode-taskmgr.ppm" | socat - UNIX-CONNECT:"$dir/mon.sock" >/dev/null 2>&1 || true
type_serial "echo TASKTEST-\$(pgrep -fc '^(/usr/bin/)?plasma-systemmonitor')" 4
echo "task-manager test: $( { grep -ao 'TASKTEST-[0-9]*' "$serial" || true; } | tail -1 | cut -d- -f2) system monitor(s) running (screen-$mode-taskmgr.png)"
# Companion apps for the demo folder (UEFI boot only; report-only, never the
# verdict): the setup dialog, then USHA VM turned on in this disposable VM
# with a tiny guest, shown in virt-manager. The demo script comes from this
# runner over QEMU's user network (10.0.2.2); nothing is added to the image.
if [ "$mode" = uefi ]; then
	shot() { echo "screendump $dir/screen-$mode-$1.ppm" | socat - UNIX-CONNECT:"$dir/mon.sock" >/dev/null 2>&1 || true; sleep 2; }
	key() { echo "sendkey $1" | socat - UNIX-CONNECT:"$dir/mon.sock" >/dev/null 2>&1 || true; sleep 1; }
	key esc; type_serial "pkill -f plasma-systemmonitor" 2
	type_serial "systemd-run --user --collect ushaos-setup" 8
	shot setup; key esc
	python3 -m http.server 8000 --bind 127.0.0.1 --directory "$(cd "$(dirname "$0")" && pwd)" >/dev/null 2>&1 &
	http=$!
	# The guest must not ask before the server listens (ISO 52037051225 was refused).
	for _ in $(seq 1 20); do curl -fsS -o /dev/null http://127.0.0.1:8000/usha-vm-demo.sh && break; sleep 0.5; done
	type_serial "curl -fsS --retry 5 --retry-connrefused http://10.0.2.2:8000/usha-vm-demo.sh -o /tmp/usha-vm-demo.sh && bash /tmp/usha-vm-demo.sh" 5
	for _ in $(seq 1 120); do grep -aqE 'VMDEMO-(READY|FAIL)' "$serial" && break; sleep 5; done  # dnf: up to 10 min
	kill "$http" 2>/dev/null || true
	echo "usha-vm demo: $( { grep -aoE 'VMDEMO-(APPLY|INSTALL)-[0-9]+|VMDEMO-(READY|FAIL)[ a-z]*' "$serial" || true; } | tr '\n' ' ')"
	if grep -aq VMDEMO-READY "$serial"; then
		sleep 15; shot vm
		type_serial "systemd-run --user --collect virt-manager --connect qemu:///session --show-domain-console usha-demo" 15
		shot vm-console
	fi
fi
# ushaos verify's whole list from the health check (backlog 34 baseline). Reported.
type_serial "sudo journalctl -b -t ushaos-verify -o cat --no-pager | sed 's/^/VERIFY: /'" 4
{ grep -a '^VERIFY: ' "$serial" | tr -d '\r' | head -30; } || true
if [ "${keytest:-0}" = 0 ]; then  # separate: shortcut not registered / not invoked / keys not delivered
	type_serial "echo USHA-DIAG-BEGIN" 2
	for c in "grep -A1 ushaos-ai /etc/xdg/kglobalshortcutsrc" "grep -A1 ushaos-ai ~/.config/kglobalshortcutsrc" \
		"busctl --user call org.kde.kglobalaccel /kglobalaccel org.kde.KGlobalAccel allComponents | tr ' ' '\\n' | grep -i usha" \
		"busctl --user call org.kde.kglobalaccel /component/ushaos_ai_desktop org.kde.kglobalaccel.Component shortcutNames" \
		"busctl --user call org.kde.kglobalaccel /component/ushaos_ai_desktop org.kde.kglobalaccel.Component invokeShortcut s _launch; sleep 5" \
		"echo DBUSTEST-\$(sudo journalctl -b -t ushaos-ai --no-pager -o cat | grep -c 'ushaos-ai: launched')"; do
		type_serial "$c" 6
	done
	echo "usha-key D-Bus invoke: $(grep -ao 'DBUSTEST-[0-9]*' "$serial" | tail -1 | cut -d- -f2) launch(es) logged"
	# Diagnostics never decide the verdict (pipefail would end the test here).
	{ sed -n '/USHA-DIAG-BEGIN/,$p' "$serial" | tr -d '\000' | grep -av '^\]3008' | tail -40; } || true
fi
kill "$(cat "$dir/qemu.pid")" 2>/dev/null || true
grep -a "USHAOS-HEALTH" "$serial" || true
[ -n "$verdict" ] || sed -n '/### /,$p' "$serial" | tr -d '\000' | tail -150
echo "verdict: ${verdict:-none (timed out or VM exited)}"
[[ "$verdict" == *"result PASS"* ]] || exit 1
# The Usha key is verified (Usha+A, I started the launcher): now a gate.
[[ "${keytest:-0}" =~ ^[0-9]+$ && "${keytest:-0}" -ge 1 ]] || { echo "usha-key test FAIL" >&2; exit 1; }
