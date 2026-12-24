#!/bin/bash
# Unattended install-to-disk test in a throwaway QEMU VM (UEFI Secure Boot):
#   1. boot the live ISO with an empty virtual disk and wait for its health check;
#   2. log in as the live user over the serial console and run Anaconda with a
#      kickstart whose liveimg payload is the medium's root image (cmdline mode,
#      whole disk);
#   3. power off, boot the disk alone and wait for the installed system's
#      health check verdict;
#   4. with USHAOS_UPDATE_TEST=1: upgrade it from Fedora's mirrors, reboot and
#      require the health check (including Chameleon convergence) to pass again.
# Changes nothing on the host beyond its working directory.
#
#   tools/install-test.sh <iso> <workdir>
set -euo pipefail
iso=$1; dir=$(mkdir -p "$2" && cd "$2" && pwd)
# Secure Boot with Microsoft keys: the installed system must boot through the
# shim and signed boot loader Anaconda writes, not only the medium's.
code=/usr/share/OVMF/OVMF_CODE_4M.ms.fd
cp /usr/share/OVMF/OVMF_VARS_4M.ms.fd "$dir/install-vars.fd"
qemu-img create -q -f qcow2 "$dir/disk.qcow2" 24G
accel=tcg; [ -w /dev/kvm ] && accel=kvm

vm() { # vm <phase> [extra qemu args...]
	local phase=$1; shift
	serial=$dir/serial-$phase.log; sock=$dir/serial-$phase.sock; : >"$serial"
	qemu-system-x86_64 -machine q35,accel=$accel,smm=on -cpu max -smp 4 -m 6144 \
		-global driver=cfi.pflash01,property=secure,value=on \
		-drive if=pflash,format=raw,unit=0,readonly=on,file="$code" \
		-drive if=pflash,format=raw,unit=1,file="$dir/install-vars.fd" \
		-drive if=virtio,format=qcow2,file="$dir/disk.qcow2" "$@" \
		-netdev user,id=n0 -device virtio-net-pci,netdev=n0 -device virtio-vga -display none \
		-chardev socket,id=ser0,path="$sock",server=on,wait=off,logfile="$serial" -serial chardev:ser0 \
		-monitor unix:"$dir/mon-$phase.sock",server,nowait -daemonize -pidfile "$dir/qemu.pid"
	echo "booting $phase ($accel)"
}
type_serial() { printf '%s\r' "$1" | socat - UNIX-CONNECT:"$sock" >/dev/null 2>&1 || true; sleep "${2:-3}"; }
running() { kill -0 "$(cat "$dir/qemu.pid")" 2>/dev/null; }
wait_log() { # wait_log <pattern> <seconds>
	local end=$((SECONDS + $2))
	until grep -aq "$1" "$serial"; do
		running || { echo "VM exited while waiting for: $1"; return 1; }
		[ $SECONDS -ge $end ] && { echo "timed out waiting for: $1"; return 1; }
		sleep 5
	done
}
stop_vm() { running && kill "$(cat "$dir/qemu.pid")" 2>/dev/null; sleep 2; true; }
health() { grep -a "USHAOS-HEALTH" "$serial" | tr -d '\r' || true; }

# The installed system keeps the serial console so the second boot can be read headless.
ks=$(cat <<'EOF'
cmdline
lang en_US.UTF-8
keyboard us
timezone Etc/UTC --utc
network --bootproto=dhcp --activate
rootpw --lock
user --name=ushaos --groups=wheel --password=ushaos-test-only --plaintext
ignoredisk --only-use=vda
zerombr
clearpart --all --initlabel --disklabel=gpt
autopart
bootloader --append="console=ttyS0,115200 console=tty0"
# cmdline installs default to multi-user.target; a desktop boots graphical.
xconfig --startxonboot
EOF
)

# 1. Live boot.
vm live -cdrom "$iso" -boot d
if ! wait_log "USHAOS-HEALTH: result" 1200; then health; stop_vm; exit 1; fi
health

# 2. Install. Anaconda ignores a kickstart when started with --liveinst (its
# find_kickstart() skips it), so it runs as an automated install with a
# liveimg payload instead. A serial login has no session bus and Anaconda needs one (it
# inhibits the screensaver at start), so it runs inside a private one.
# The marker is assembled at run time so the echoed command line
# never matches it.
type_serial "" 2; type_serial liveuser 8
type_serial "echo $(printf '%s\n' "$ks" | base64 -w0) | base64 -d > /tmp/ks.cfg" 2
# The payload is the live medium's own root image, so the installed system is
# exactly what was booted and checked.
type_serial "img=\$(ls /run/initramfs/live/LiveOS/*.img | head -1); echo \"payload \$img\"; echo \"liveimg --url=file://\$img\" >> /tmp/ks.cfg" 2
# Anaconda's own logs stream to the serial console, so a stall shows where.
type_serial "sudo sh -c 'touch /tmp/anaconda.log /tmp/packaging.log /tmp/storage.log; tail -n0 -F /tmp/anaconda.log /tmp/packaging.log > /dev/ttyS0 2>&1 &'" 2
type_serial "sudo setenforce 0; sudo dbus-run-session -- anaconda --cmdline --kickstart=/tmp/ks.cfg 2>&1 | tee /tmp/inst.out; rc=\${PIPESTATUS[0]}; sudo tail -30 /tmp/storage.log; echo \"INSTALL-\"\"DONE rc=\$rc\"" 5
# A kickstart without a reboot directive ends at "Installation complete. Press
# ENTER to quit"; ENTER then reboots the VM. The marker only appears if
# Anaconda exits early with an error.
if ! wait_log "INSTALL-DONE rc=\|Installation complete. Press ENTER" 2700; then
	sed -n '/USHAOS-HEALTH: result/,$p' "$serial" | tr -d '\000' | tail -200; stop_vm; exit 1
fi
if ! grep -aq "Installation complete. Press ENTER" "$serial"; then
	sed -n '/USHAOS-HEALTH: result/,$p' "$serial" | tr -d '\000' | tail -200; stop_vm; echo "verdict: install failed"; exit 1
fi
echo "install complete"
type_serial "" 5
wait_log "reboot: Restarting system" 300 || true
stop_vm

installed_pass() { # the current serial log shows an installed-system PASS under Secure Boot
	grep -aq "USHAOS-HEALTH: begin.*live=no" "$serial" &&
		grep -aq "USHAOS-HEALTH: secure-boot ok SecureBoot enabled" "$serial" &&
		[[ "$(grep -a "USHAOS-HEALTH: result" "$serial" | tail -1)" == *"result PASS"* ]]
}

# 3. Installed boot: the disk alone.
vm installed -boot c
wait_log "USHAOS-HEALTH: result" 1200 || true
health
if ! installed_pass; then stop_vm; echo "verdict: installed system did not pass"; exit 1; fi
echo "verdict: installed system PASS"
[ "${USHAOS_UPDATE_TEST:-0}" = 1 ] || { stop_vm; exit 0; }

# 4. Update the installed system from Fedora's mirrors, reboot, check again.
# The health check includes Chameleon convergence: an update must not leave
# UshaOS wanting changes.
type_serial "" 2; type_serial ushaos 4; type_serial ushaos-test-only 8
type_serial "echo ushaos-test-only | sudo -S dnf -y upgrade --refresh > /tmp/upd.out 2>&1; rc=\$?; tail -25 /tmp/upd.out; echo \"UPDATE-\"\"DONE rc=\$rc\"" 5
if ! wait_log "UPDATE-DONE rc=" 2400; then tail -60 "$serial"; stop_vm; exit 1; fi
sed -n '/USHAOS-HEALTH: result/,$p' "$serial" | tr -d '\000' | tail -40
grep -aq "UPDATE-DONE rc=0" "$serial" || { stop_vm; echo "verdict: update failed"; exit 1; }
type_serial "echo ushaos-test-only | sudo -S poweroff" 5
for _ in $(seq 1 60); do running || break; sleep 2; done
stop_vm
vm updated -boot c
wait_log "USHAOS-HEALTH: result" 1200 || true
health
stop_vm
installed_pass && echo "verdict: updated system PASS" || { echo "verdict: updated system did not pass"; exit 1; }
