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
#   5. with USHAOS_BOOT_HEALTH_TEST=1 (ADR 0014): add a failing required check,
#      apply a one-file transaction and reboot; boot-health must roll it back
#      and reboot, and the next boot must find nothing new to blame.
# Changes nothing on the host beyond its working directory.
#
#   tools/install-test.sh <iso> <workdir>
set -euo pipefail
iso=$1; dir=$(mkdir -p "$2" && cd "$2" && pwd)
# Secure Boot with Microsoft keys: the installed system must boot through the
# shim and signed boot loader Anaconda writes, not only the medium's.
code=/usr/share/OVMF/OVMF_CODE_4M.ms.fd
cp /usr/share/OVMF/OVMF_VARS_4M.ms.fd "$dir/install-vars.fd"
# The target disk: qcow2 (default, the figures in docs/INSTALL_PERFORMANCE.md)
# or a sparse raw file, to tell qcow2 write cost apart from the copy itself.
fmt=${USHAOS_INSTALL_DISK:-qcow2}
case $fmt in qcow2|raw) ;; *) echo "USHAOS_INSTALL_DISK: qcow2 or raw" >&2; exit 2 ;; esac
qemu-img create -q -f "$fmt" "$dir/disk.$fmt" 24G
echo "install disk: $fmt"
accel=tcg; [ -w /dev/kvm ] && accel=kvm

vm() { # vm <phase> [extra qemu args...]
	local phase=$1; shift
	serial=$dir/serial-$phase.log; sock=$dir/serial-$phase.sock; : >"$serial"
	qemu-system-x86_64 -machine q35,accel=$accel,smm=on -cpu max -smp 4 -m 6144 \
		-global driver=cfi.pflash01,property=secure,value=on \
		-drive if=pflash,format=raw,unit=0,readonly=on,file="$code" \
		-drive if=pflash,format=raw,unit=1,file="$dir/install-vars.fd" \
		-drive if=virtio,format=$fmt,file="$dir/disk.$fmt" "$@" \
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

# Timing (backlog 56: the first human boot's largest complaint was install
# time). Host-side phase times, plus each Anaconda progress line stamped in the
# guest ("IT <epoch> <line>"); timing_report turns them into stage durations.
timing="$dir/install-timing.tsv"; printf 'phase\tseconds\n' >"$timing"
mark() { printf '%s\t%s\n' "$1" "$((SECONDS - ${2:-0}))" >>"$timing"; }
timing_report() {
	echo "INSTALL-TIMING phases (host clock):"; sed 1d "$timing" | sed 's/^/  /'
	echo "INSTALL-TIMING Anaconda stages (guest clock, seconds until the next line):"
	tr -d '\r' <"$dir/serial-live.log" | sed -n 's/^IT \([0-9]\{9,\}\) \(.*\)/\1 \2/p' | {
		# No awk on the worker (it is absent from the job container).
		t=; l=
		while read -r n rest; do
			[ -n "$t" ] && printf '  %5d  %s\n' "$((n - t))" "$l"
			t=$n; l=$rest
		done
		[ -n "$t" ] && printf '  %5s  %s\n' - "$l"
		true
	}
	grep -ah "USHAOS-HEALTH: boot-time" "$dir"/serial-installed.log 2>/dev/null | tr -d '\r' | sed 's/^/  installed /'
}

# 1. Live boot.
t0=$SECONDS
# The install medium: QEMU's emulated SATA DVD drive (default, the figures in
# docs/INSTALL_PERFORMANCE.md) or virtio-scsi. Measured the same (copy 325 vs
# 344 s on one ISO), so the medium does not bound the copy.
case "${USHAOS_INSTALL_MEDIUM:-cdrom}" in
	cdrom) medium=(-cdrom "$iso") ;;
	virtio) medium=(-device virtio-scsi-pci,id=scsi0
		-drive if=none,id=cd0,media=cdrom,readonly=on,format=raw,file="$iso"
		-device scsi-cd,drive=cd0,bus=scsi0.0,bootindex=0) ;;
	*) echo "USHAOS_INSTALL_MEDIUM: cdrom or virtio" >&2; exit 2 ;;
esac
echo "install medium: ${USHAOS_INSTALL_MEDIUM:-cdrom}"
vm live "${medium[@]}" -boot d
if ! wait_log "USHAOS-HEALTH: result" 1200; then health; stop_vm; exit 1; fi
health
mark live-boot-to-health "$t0"

# Copy benchmark (backlog 56), USHAOS_INSTALL_BENCH=copy (or read: the read steps
# only; prefetch: rsync with 4 readers decompressing ahead of it): instead of installing,
# time the three parts of Anaconda's copy separately in the live session, with
# caches dropped before each. 0) read the image file itself, sequentially
# (the medium without decompression); 1) read every file of the payload image (source
# read and decompression alone), then with 4 readers; 2) Anaconda's own rsync onto the target disk
# as Btrfs zstd:1, Fedora's default; 3) the same files through tar without
# ACLs or xattrs (write cost without rsync's per-file work and labels).
bench=${USHAOS_INSTALL_BENCH:-}
if [ "$bench" = copy ] || [ "$bench" = read ] || [ "$bench" = prefetch ]; then
	type_serial "" 2; type_serial liveuser 8
	type_serial "echo $(base64 -w0 <<'BENCH'
set -u
img=$(ls /run/initramfs/live/LiveOS/*.img | head -1)
mkdir -p /mnt/src /mnt/dst; mount -o ro,loop "$img" /mnt/src
files=$(find /mnt/src -xdev -type f | wc -l); bytes=$(du -sxb /mnt/src | cut -f1)
echo "CB-""INFO img=$img files=$files bytes=$bytes"
t() { sync; echo 3 >/proc/sys/vm/drop_caches; s=$(date +%s); "$@"; rc=$?; sync; echo "$(( $(date +%s) - s )) rc=$rc"; }
fresh() { umount /mnt/dst 2>/dev/null; wipefs -qa /dev/vda; mkfs.btrfs -qf /dev/vda >/dev/null && mount -o compress=zstd:1 /dev/vda /mnt/dst; }
if [ "${1:-}" = prefetch ]; then
	# Anaconda's rsync while 4 readers decompress the same files ahead of it,
	# in rsync's (sorted) order, so rsync mostly reads from the page cache.
	fresh; sync; echo 3 >/proc/sys/vm/drop_caches; s=$(date +%s)
	( cd /mnt/src && find . -xdev -type f -print0 | LC_ALL=C sort -z | xargs -0 -P4 -n200 cat >/dev/null; echo $(( $(date +%s) - s )) >/tmp/pf.done ) &
	rsync -pogAXtlHrDx --no-inc-recursive /mnt/src/ /mnt/dst/; rc=$?; sync; e=$(( $(date +%s) - s )); wait
	echo "CB-""PREFETCH rsync_seconds=$e rc=$rc prefetch_seconds=$(cat /tmp/pf.done) used=$(du -sxb /mnt/dst | cut -f1)"
	umount /mnt/dst /mnt/src; wipefs -qa /dev/vda; echo "CB-""DONE"; exit 0
fi
r=$(t sh -c 'cat "$1" >/dev/null' _ "$img"); echo "CB-""SEQ seconds=$r (image file, sequential, no decompression)"
r=$(t sh -c 'find /mnt/src -xdev -type f -print0 | xargs -0 cat >/dev/null'); echo "CB-""READ seconds=$r"
r=$(t sh -c 'find /mnt/src -xdev -type f -print0 | xargs -0 -P4 -n500 cat >/dev/null'); echo "CB-""READ4 seconds=$r (4 readers)"
[ "${1:-}" = read ] && { umount /mnt/src; echo "CB-""DONE"; exit 0; }
fresh; r=$(t rsync -pogAXtlHrDx --no-inc-recursive /mnt/src/ /mnt/dst/); echo "CB-""RSYNC seconds=$r used=$(du -sxb /mnt/dst | cut -f1)"
fresh; r=$(t sh -c 'tar -C /mnt/src -cf - . | tar -C /mnt/dst -xf -'); echo "CB-""TAR seconds=$r"
umount /mnt/dst /mnt/src; wipefs -qa /dev/vda
echo "CB-""DONE"
BENCH
) | base64 -d > /tmp/bench.sh; sudo bash /tmp/bench.sh $bench 2>&1 | tail -20" 5
	if ! wait_log "CB-DONE" 5400; then grep -a "CB-" "$serial" | tr -d '\r'; stop_vm; echo "verdict: copy benchmark failed"; exit 1; fi
	grep -a "^CB-" "$serial" | tr -d '\r' | tee -a "$timing"
	stop_vm; echo "verdict: copy benchmark PASS"; exit 0
fi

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
# Anaconda's own logs stream to the serial console, stamped "LG <epoch>", so a
# stall shows where and for how long (its logs carry no time on the console).
type_serial "sudo sh -c 'touch /tmp/anaconda.log /tmp/packaging.log /tmp/storage.log /tmp/program.log; tail -n0 -F /tmp/anaconda.log /tmp/packaging.log /tmp/program.log /tmp/storage.log 2>&1 | while IFS= read -r l; do printf \"LG %s %s\\n\" \"\$(date +%s)\" \"\$l\"; done > /dev/ttyS0 &'" 2
t1=$SECONDS
type_serial "sudo setenforce 0; sudo dbus-run-session -- anaconda --cmdline --kickstart=/tmp/ks.cfg 2>&1 | while IFS= read -r l; do printf 'IT %s %s\\n' \"\$(date +%s)\" \"\$l\"; done | tee /tmp/inst.out; rc=\${PIPESTATUS[0]}; sudo tail -30 /tmp/storage.log; echo \"INSTALL-\"\"DONE rc=\$rc\"" 5
# A kickstart without a reboot directive ends at "Installation complete. Press
# ENTER to quit"; ENTER then reboots the VM. The marker only appears if
# Anaconda exits early with an error.
# The stamped copy of Anaconda's output only passes whole lines, and its final
# "Press ENTER" prompt has no newline: its last full line, "Complete!", marks
# success instead (backlog 56 timing; first timed run, 577170b).
done_re='IT [0-9]* Complete!'
if ! wait_log "INSTALL-DONE rc=\|Installation complete. Press ENTER\|$done_re" 2700; then
	sed -n '/USHAOS-HEALTH: result/,$p' "$serial" | tr -d '\000' | tail -200; stop_vm; exit 1
fi
if ! grep -aq "Installation complete. Press ENTER\|$done_re" "$serial"; then
	sed -n '/USHAOS-HEALTH: result/,$p' "$serial" | tr -d '\000' | tail -200; stop_vm; echo "verdict: install failed"; exit 1
fi
echo "install complete"
mark anaconda-run "$t1"
type_serial "" 5
wait_log "reboot: Restarting system" 300 || true
stop_vm

installed_pass() { # the current serial log shows an installed-system PASS under Secure Boot
	grep -aq "USHAOS-HEALTH: begin.*live=no" "$serial" &&
		grep -aq "USHAOS-HEALTH: secure-boot ok SecureBoot enabled" "$serial" &&
		[[ "$(grep -a "USHAOS-HEALTH: result" "$serial" | tail -1)" == *"result PASS"* ]]
}

login() { type_serial "" 2; type_serial ushaos 4; type_serial ushaos-test-only 8; }
as_root() { # as_root <script>: run a script as root in the logged-in serial session
	type_serial "echo $(printf '%s\n' "$1" | base64 -w0) | base64 -d > /tmp/step.sh; echo ushaos-test-only | sudo -S bash /tmp/step.sh" 5
}
boot_health_test() { # 5. A transaction that fails boots is rolled back (ADR 0014).
	[ "${USHAOS_BOOT_HEALTH_TEST:-0}" = 1 ] || return 0
	# Test-only drop-in: one failed boot is enough, and the verdicts go to the
	# serial console. The os-release mode drift gives a one-file transaction.
	login
	as_root 'set -e
d=/etc/ushaos/health/required.d; mkdir -p "$d" /etc/systemd/system/ushaos-boot-health.service.d
printf "#!/bin/sh\nexit 1\n" >"$d/10-install-test"; chmod 755 "$d/10-install-test"
printf "[Service]\nExecStart=\nExecStart=/usr/bin/ushaos boot-health --max-failures 1 --reboot\nStandardOutput=file:/dev/ttyS0\n" \
	>/etc/systemd/system/ushaos-boot-health.service.d/install-test.conf
systemctl daemon-reload
echo "boot-health state: $(cat /var/lib/ushaos/boot-health.json)"
chmod 600 /etc/os-release; ushaos apply --yes | tail -1
echo "BH-""ARMED"; systemctl reboot'
	wait_log "BH-ARMED" 300 || { tail -40 "$serial"; return 1; }
	if ! wait_log "boot unhealthy: red" 1500; then tail -60 "$serial" | tr -d '\000'; echo "verdict: boot-health did not roll back"; return 1; fi
	grep -a "boot unhealthy\|rolling back\|boot-health state" "$serial" | tr -d '\r'
	sleep 30  # the serial getty starts after the second reboot
	login
	as_root 'echo "BH-""CHECK $(ushaos history | tail -1 | awk "{print \$2}") $(stat -c %a /etc/os-release)"'
	wait_log "BH-CHECK " 120 || return 1
	grep -aq "BH-CHECK rolled-back 600" "$serial" || { grep -a "BH-CHECK " "$serial"; echo "verdict: boot-health rollback incomplete"; return 1; }
	echo "verdict: boot-health rolled back the failing transaction"
}

rescue_test() { # ADR 0017: the deferred rescue entry is built by its service.
	# The timer waits 5 minutes after boot; start the service now instead.
	login
	as_root 'n0=$(ls /boot/loader/entries | grep -c -- -0-rescue.conf); s=$(date +%s)
systemctl start ushaos-rescue-image.service; rc=$?
echo "RI-""CHECK before=$n0 after=$(ls /boot/loader/entries | grep -c -- -0-rescue.conf) rc=$rc seconds=$(( $(date +%s) - s ))"'
	wait_log "RI-CHECK " 900 || { echo "verdict: rescue image service did not finish"; return 1; }
	local l; l=$(grep -a "RI-CHECK " "$serial" | grep -v '"' | tail -1 | tr -d '\r')
	echo "$l"
	[[ "$l" == *"before=0 after=1 rc=0"* ]] || { echo "verdict: rescue entry not deferred and then built"; return 1; }
	echo "verdict: rescue entry deferred past the install, then built"
}

new_user_test() { # Backlog 62, 63: a user created the way Plasma Setup does (AccountsService)
	# gets the text-only Start, a fixed panel and Usha+A, I on the installed system.
	login
	as_root 'set -e
busctl call org.freedesktop.Accounts /org/freedesktop/Accounts org.freedesktop.Accounts CreateUser ssi setuptest "Setup Test" 1 >/dev/null
echo setuptest:ushaos-test-only | chpasswd
# Plasma Login Manager (Fedora 45 KDE) reads [Autologin] from /etc/plasmalogin.conf.d/.
mkdir -p /etc/plasmalogin.conf.d
printf "[Autologin]\nUser=setuptest\nSession=plasma\n" >/etc/plasmalogin.conf.d/zz-install-test.conf
systemctl restart display-manager
for i in $(seq 120); do pgrep -u setuptest -x plasmashell >/dev/null && break; sleep 2; done
sleep 30
u=$(id -u setuptest)
js='"'"'var o = []; panels().forEach(function (p) { p.widgets().forEach(function (w) { if (w.type == "org.kde.plasma.kickoff") { w.currentConfigGroup = ["General"]; o.push("label=" + w.readConfig("menuLabel", "unset") + " icon=[" + w.readConfig("icon", "unset") + "] floating=" + p.floating); } }); }); print(o.join(";"));'"'"'
p=$(runuser -u setuptest -- env DBUS_SESSION_BUS_ADDRESS=unix:path=/run/user/$u/bus busctl --user call org.kde.plasmashell /PlasmaShell org.kde.PlasmaShell evaluateScript s "$js" || true)
echo "NU-""PANEL $p"
echo "NU-""SHORTCUT $(grep -A1 "ushaos-ai" /home/setuptest/.config/kglobalshortcutsrc | tr "\n" " ")"
echo "NU-""READY"'
	wait_log "NU-READY" 600 || { echo "verdict: new user session did not start"; return 1; }
	local m=$dir/mon-installed.sock c
	for c in "sendkey meta_l-a" "sendkey i"; do echo "$c" | socat - UNIX-CONNECT:"$m" >/dev/null 2>&1 || true; sleep 1; done
	sleep 8
	echo "screendump $dir/screen-new-user.ppm" | socat - UNIX-CONNECT:"$m" >/dev/null 2>&1 || true
	as_root 'echo "NU-""KEY $(journalctl -b -t ushaos-ai --no-pager -o cat | grep -c "ushaos-ai: launched")"'
	wait_log "NU-KEY " 120 || return 1
	grep -a "NU-PANEL \|NU-SHORTCUT \|NU-KEY " "$serial" | grep -v '"NU-' | tr -d '\r'
	local rc=0
	grep -aq 'NU-PANEL .*label=Start icon=\[\] floating=false' "$serial" || { echo "verdict: new user's panel is not text-only and fixed"; rc=1; }
	grep -aq 'NU-KEY [1-9]' "$serial" || { echo "verdict: Usha+A, I did not start UshaOS AI for the new user"; rc=1; }
	[ $rc = 0 ] && echo "verdict: new user has Start, a fixed panel and Usha+A, I"
	return $rc
}

maximize_test() { # Backlog 64: Usha+Up maximizes (and toggles back), Usha+Shift+Up maximizes.
	# KWin's own scripting reads the active window's size against the maximize area.
	as_root 'u=$(id -u setuptest); cat >/tmp/max.js <<"J"
var w = workspace.activeWindow; var a = workspace.clientArea(KWin.MaximizeArea, w);
var s = "USHA-MAX " + (w ? w.resourceClass : "none") + " " + (w ? w.frameGeometry.width + "x" + w.frameGeometry.height : "-") + " area " + a.width + "x" + a.height;
console.info(s); print(s);
callDBus("org.kde.KWin", "/UshaProbe", "org.ushaos.MaxProbe", "Report", s);
J
chmod 644 /tmp/max.js
cat >/tmp/maxcheck.sh <<S
# print() logs under kwin_scripting, which shows warnings only by default, so
# the probe also reports through console.info and a D-Bus call watched here.
label=\$1; r="runuser -u setuptest -- env DBUS_SESSION_BUS_ADDRESS=unix:path=/run/user/$u/bus"; k="\$r busctl --user"
\$k call org.kde.KWin /Scripting org.kde.kwin.Scripting unloadScript s ushaosmax >/dev/null 2>&1
\$r stdbuf -oL timeout 8 busctl --user monitor >/tmp/mx-\$label.out 2>&1 & sleep 1
id=\$(\$k call org.kde.KWin /Scripting org.kde.kwin.Scripting loadScript ss /tmp/max.js ushaosmax | cut -d" " -f2)
\$k call org.kde.KWin /Scripting/Script\$id org.kde.kwin.Script run >/dev/null; sleep 3; wait
v=\$(journalctl -b _UID=$u -g USHA-MAX -o cat --no-pager | tail -1)
[ -n "\$v" ] || v=\$(grep -ao "USHA-MAX[^\\"]*" /tmp/mx-\$label.out | tail -1)
echo "MX-""\$label \$v"
S
echo "MX-""SETUP"'
	wait_log "MX-SETUP" 60 || return 1
	local m=$dir/mon-installed.sock
	key() { echo "sendkey $1" | socat - UNIX-CONNECT:"$m" >/dev/null 2>&1 || true; sleep 3; }
	key esc; key ctrl-alt-t; sleep 5  # Konsole opens in its own, smaller window
	as_root 'bash /tmp/maxcheck.sh OPEN'; key meta_l-up
	as_root 'bash /tmp/maxcheck.sh UP'; key meta_l-up
	as_root 'bash /tmp/maxcheck.sh UPAGAIN'; key meta_l-shift-up
	as_root 'bash /tmp/maxcheck.sh SHIFTUP'
	wait_log "MX-SHIFTUP " 60 || return 1
	echo "screendump $dir/screen-maximize.ppm" | socat - UNIX-CONNECT:"$m" >/dev/null 2>&1 || true
	local l; l=$(grep -a "MX-OPEN \|MX-UP \|MX-UPAGAIN \|MX-SHIFTUP " "$serial" | grep -v '"MX-' | tr -d '\r')
	echo "$l"
	full() { printf '%s\n' "$l" | grep -a "MX-$1 " | tail -1 | awk '{print (($(NF-2) == $NF) ? "yes" : "no")}'; }  # parenthesized for mawk
	if ! printf '%s\n' "$l" | grep -q "USHA-MAX"; then
		echo "verdict: maximize probe gave no reading (KWin script output not captured)"; return 1; fi
	if [ "$(full OPEN)" = no ] && [ "$(full UP)" = yes ] && [ "$(full UPAGAIN)" = no ] && [ "$(full SHIFTUP)" = yes ]; then
		echo "verdict: Usha+Up and Usha+Shift+Up maximize"; return 0; fi
	echo "verdict: maximize shortcuts did not behave (open, up, up again, shift+up: $(full OPEN) $(full UP) $(full UPAGAIN) $(full SHIFTUP); expected no yes no yes)"
	return 1
}

# 3. Installed boot: the disk alone.
t2=$SECONDS
vm installed -boot c
wait_log "USHAOS-HEALTH: result" 1200 || true
mark installed-boot-to-health "$t2"
mark total-iso-start-to-installed-health "$t0"
health
timing_report
if ! installed_pass; then stop_vm; echo "verdict: installed system did not pass"; exit 1; fi
echo "verdict: installed system PASS"
rescue_test || { stop_vm; exit 1; }
new_user_test || { stop_vm; exit 1; }
maximize_test || { stop_vm; exit 1; }
if [ "${USHAOS_UPDATE_TEST:-0}" != 1 ]; then rc=0; boot_health_test || rc=1; stop_vm; exit "$rc"; fi

# 4. Update the installed system from Fedora's mirrors, reboot, check again.
# The health check includes Chameleon convergence: an update must not leave
# UshaOS wanting changes.
login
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
installed_pass || { stop_vm; echo "verdict: updated system did not pass"; exit 1; }
echo "verdict: updated system PASS"
rc=0; boot_health_test || rc=1; stop_vm; exit "$rc"
