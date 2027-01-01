#!/bin/bash
# UshaOS boot health check. Read the results with:
#   journalctl -b -u ushaos-healthcheck
# Each check prints "USHAOS-HEALTH: <name> ok|FAIL ..."; the last line is the
# verdict. Copies go to the first working serial port (VM boot tests).
set -u
say() {
	echo "USHAOS-HEALTH: $*"
	# ttyS0 on x86_64 (and other PCs); ttyAMA0 on ARM virtual machines.
	local t
	for t in /dev/ttyS0 /dev/ttyAMA0; do
		{ [ -w "$t" ] && echo "USHAOS-HEALTH: $*" >"$t"; } 2>/dev/null && break
	done
	return 0
}
fails=0
# Output is captured in a variable, not a temp file: a confined service
# context may not write /tmp, and a failed redirect would skip the check.
check() {
	local name=$1 out rc; shift
	out=$("$@" 2>&1); rc=$?
	if [ "$rc" -eq 0 ]; then
		say "$name ok $(printf '%s' "$out" | head -c 160 | tr '\n' ' ')"
	else
		say "$name FAIL (exit $rc) $(printf '%s' "$out" | tail -c 400 | tr '\n' ' ')"
		fails=$((fails + 1))
	fi
}
wait_for() { # wait_for <seconds> <command...>
	local end=$((SECONDS + $1)); shift
	until "$@"; do [ $SECONDS -ge $end ] && return 1; sleep 3; done
}
# The live image autologins a desktop session; an installed system waits at the
# login screen, so its session-scoped checks are reported as skipped, not run.
live=no; [ -d /run/initramfs/live ] && live=yes
session() { # session <name> <command...>: run only where a session is expected
	if [ "$live" = yes ]; then check "$@"; else say "$1 skip (installed system: no session before login)"; fi
}
session_user() { loginctl list-users --no-legend 2>/dev/null | awk '$2 != "root" {print $2; exit}'; }
as_user() { local u; u=$(session_user); [ -n "$u" ] || { echo "no desktop session user"; return 1; }
	runuser -u "$u" -- env XDG_RUNTIME_DIR="/run/user/$(id -u "$u")" "$@"; }

. /etc/os-release
say "begin $PRETTY_NAME, kernel $(uname -r), $(systemd-detect-virt 2>/dev/null || echo unknown-virt), live=$live"
# Text identity (ADR 0012, backlog 67): the shown name is UshaOS with no
# "Fedora" (installer title, login banner, boot entries); the ID stays Fedora's.
check identity sh -c '. /etc/os-release; echo "$PRETTY_NAME; boot entries: $(grep -h "^title" /boot/loader/entries/*.conf 2>/dev/null | sort -u | tr "\n" ";")"
	[ "$NAME" = UshaOS ] && [ "$ID" = fedora ] && case "$PRETTY_NAME" in *Fedora*) exit 1 ;; esac &&
	! grep -qh "^title.*Fedora" /boot/loader/entries/*.conf 2>/dev/null'
check uefi test -d /sys/firmware/efi
check secure-boot sh -c 'mokutil --sb-state 2>/dev/null || echo "state unknown"'
check display-manager wait_for 120 systemctl is-active --quiet display-manager.service
session plasma-session wait_for 180 pgrep -x plasmashell
check network wait_for 60 sh -c 'nmcli -t -f STATE general | grep -Eq "^connected"'
if [ "$live" = yes ]; then
	check storage sh -c 'findmnt -no SOURCE,FSTYPE / && f=/var/tmp/ushaos-hc.$$ && echo ok >"$f" && rm "$f"'
else  # an installed root is a real block-device filesystem, never the live overlay
	check storage sh -c 'findmnt -no SOURCE,FSTYPE / && ! findmnt -no FSTYPE / | grep -qx overlay && f=/var/tmp/ushaos-hc.$$ && echo ok >"$f" && rm "$f"'
fi
# Memory compression: Fedora's zram-generator gives compressed swap in RAM.
check memory-compression sh -c 'swapon --show=NAME --noheadings | grep -q zram && zramctl --noheadings -o NAME,ALGORITHM,DISKSIZE,DATA,COMPR'
check chameleon-converged sh -c 'ushaos plan | tee /dev/stderr | grep -q "no changes"'
check chameleon-hardware ushaos hardware
# Backlog 35. systemd-analyze refuses while boot is unfinished, and this
# oneshot unit is part of boot, so the same arithmetic is done here from the
# manager's timestamps, up to graphical.target (the desktop), in seconds.
graphical_at() { systemctl show graphical.target -p ActiveEnterTimestampMonotonic --value; }
boot_time() { local g; wait_for 60 sh -c '[ "$(systemctl show graphical.target -p ActiveEnterTimestampMonotonic --value)" -gt 0 ]'; g=$(graphical_at)
	[ "${g:-0}" -gt 0 ] || { echo "unknown (graphical.target not reached)"; return 0; }
	systemctl show -p FirmwareTimestampMonotonic -p LoaderTimestampMonotonic -p InitRDTimestampMonotonic \
		-p UserspaceTimestampMonotonic | awk -F= -v g="$g" '{t[$1]=$2} END {
		f=t["FirmwareTimestampMonotonic"]; l=t["LoaderTimestampMonotonic"]; i=t["InitRDTimestampMonotonic"]; u=t["UserspaceTimestampMonotonic"]
		if (f > 0) printf "firmware %.1fs loader %.1fs ", (f-l)/1e6, l/1e6
		if (i > 0) printf "kernel %.1fs initrd %.1fs ", i/1e6, (u-i)/1e6; else printf "kernel %.1fs ", u/1e6
		printf "userspace %.1fs kernel-to-desktop %.1fs\n", (g-u)/1e6, g/1e6 }'; }
check boot-time boot_time
# Where the time goes: the three services that took longest to start
# (blame's measure: activating to active). Reported only.
boot_slowest() { systemctl list-units --type=service --state=active --no-legend --plain | awk '{print $1}' \
	| xargs -r systemctl show -p Id -p InactiveExitTimestampMonotonic -p ActiveEnterTimestampMonotonic \
	| awk -F= 'function out() { if (x > 0 && a > x) printf "%.2f %s\n", (a-x)/1e6, id; id=""; x=a=0 }
		$0=="" {out(); next} $1=="Id"{id=$2} $1=="InactiveExitTimestampMonotonic"{x=$2}
		$1=="ActiveEnterTimestampMonotonic"{a=$2} END {out()}' \
	| sort -rn | head -3 | awk '{printf "%s%s %ss", (NR>1?"; ":""), $2, $1} END {print ""}'; }
check boot-slowest boot_slowest
# Backlog 30: devices without a driver. Reported, not judged: in basic graphics
# mode the GPU has none by design.
devices_report() { local out; out=$(ushaos devices)  # the verdict lines first: output is cut at 160 bytes
	echo "$out" | grep -E "^no (function )?driver|^every device" | sed 's/ (no GPU driver.*//' | tr '\n' ' '
	echo "($(echo "$out" | grep -c driver=) devices)"; true; }
check devices devices_report
# Backlog 34: packaged files changed since install. Reported until a fresh
# image's baseline is measured; the first unexpected path comes with the verdict.
# --quick: the full digest check took over 300 s in the CI VM (ISO 51724047178).
integrity() { local out rc start=$SECONDS; out=$(timeout 300 ushaos verify --quick); rc=$?
	[ "$rc" = 124 ] && { echo "unknown: rpm -Va took over 300 s"; return 0; }
	printf '%s\n' "$out" | logger -t ushaos-verify  # the whole list, for the boot test's evidence
	echo "$out" | sed -n '1p;/^unexpected:/{p;q}'; echo "($((SECONDS - start)) s)"; true; }
check integrity integrity
# Each unexpected path on its own line (up to 10), so every test's evidence,
# including the installed-disk test, has the whole list. Reported only.
journalctl -b -t ushaos-verify -o cat --no-pager 2>/dev/null | grep '^unexpected:' | head -10 \
	| while read -r line; do say "integrity-detail $line"; done
# ADR 0017: the install defers the rescue entry to a timer after first boot.
rescue_image() {
	if ls /boot/loader/entries/*-0-rescue.conf >/dev/null 2>&1; then echo present
	elif [ "$live" = yes ]; then echo "live session: built after installation"
	else systemctl is-enabled --quiet ushaos-rescue-image.timer && echo "deferred: ushaos-rescue-image.timer"; fi
}
check rescue-image rescue_image
check lexe-runtime sh -c 'test -x /usr/bin/lexe && test -x /usr/bin/lexe-ui && echo /usr/bin/lexe'
session lexe-integration wait_for 120 as_user lexe integrate --verify
if [ "$live" = yes ]; then
	check sandbox as_user bwrap --ro-bind / / --unshare-all --die-with-parent true
else
	check sandbox runuser -u nobody -- bwrap --ro-bind / / --unshare-all --die-with-parent true
fi
# ADR 0009 step 1: inside ushaos-offline only loopback exists; outside there is more.
offline_net() { local inside
	inside=$("$@" ushaos-offline cat /proc/net/dev | awk -F: 'NR>2 {gsub(/ /, "", $1); print $1}')
	echo "inside: $inside"; [ "$inside" = lo ] && [ "$(awk 'NR>2' /proc/net/dev | wc -l)" -gt 1 ]; }
if [ "$live" = yes ]; then check offline-sandbox offline_net as_user
else check offline-sandbox offline_net runuser -u nobody --; fi
# ADR 0009 open question, measured not assumed: does IPAddressDeny=any block a
# user scope (reported not to), and a system scope run as the user? Reports
# only; the outcome decides the per-app design, not this check's verdict.
net_measure() { local u probe; u=$(session_user)
	probe='timeout 5 bash -c "exec 3<>/dev/tcp/1.1.1.1/443" 2>/dev/null && echo open || echo blocked'
	echo "baseline=$(as_user bash -c "$probe")" \
		"user-scope=$(as_user systemd-run --user --scope -q -p IPAddressDeny=any bash -c "$probe" 2>&1 | tail -1)" \
		"system-scope=$(systemd-run --scope -q --uid="$u" -p IPAddressDeny=any bash -c "$probe" 2>&1 | tail -1)"; }
session net-policy-measure net_measure
# ADR 0009 step 2 (experimental): ushaos-net's root helper. An empty policy must block,
# an allowed address must open, and the app must not escape through the user's own
# service manager (systemd-run --user starting a process outside the scope).
net_allow() { local u uid rt probe ns none one esc; u=$(session_user); uid=$(id -u "$u"); rt="/run/user/$uid"
	probe='timeout 5 bash -c "exec 3<>/dev/tcp/1.1.1.1/443" 2>/dev/null && echo open || echo blocked'
	ns() { /usr/libexec/ushaos/net-scope --uid "$uid" --env XDG_RUNTIME_DIR="$rt" \
		--env DBUS_SESSION_BUS_ADDRESS="unix:path=$rt/bus" "$@" 2>&1 | tail -1; }
	mkdir -p /etc/ushaos/net
	: >/etc/ushaos/net/health-none.policy; echo "allow 1.1.1.1/32" >/etc/ushaos/net/health-one.policy
	none=$(ns health-none -- bash -c "$probe")
	one=$(ns health-one -- bash -c "$probe")
	esc=$(ns health-none -- systemd-run --user --scope -q bash -c "$probe")
	rm -f /etc/ushaos/net/health-none.policy /etc/ushaos/net/health-one.policy
	rmdir /etc/ushaos/net 2>/dev/null || true
	[ "$esc" = open ] || esc="blocked ($(printf '%s' "$esc" | head -c 60))"
	echo "empty-policy=$none allow-1.1.1.1=$one escape-via-user-manager=$esc"
	[ "$none" = blocked ] && [ "$one" = open ] && [ "${esc%% *}" = blocked ]; }
session net-allow-list net_allow
# Backlog 39: ushaos run's limits, read back from the scope's own cgroup.
run_limits() { local got want="67108864 50000 100000 20 nice=10"
	got=$(as_user ushaos run --priority low --memory 64M --cpus 0.5 -- sh -c \
		'cg=/sys/fs/cgroup$(cut -d: -f3 /proc/self/cgroup); echo "$(cat "$cg/memory.max") $(cat "$cg/cpu.max") $(cat "$cg/cpu.weight") nice=$(cut -d" " -f19 /proc/self/stat)"' 2>&1)
	echo "$got"; [ "$got" = "$want" ]; }
session run-limits run_limits
# --cpu-set: the CPUs the process may actually use (taskset; the cpuset
# controller is not delegated to user managers, measured in ISO 51724047178).
run_cpuset() { local inside; inside=$(as_user ushaos run --cpu-set 0 -- grep Cpus_allowed_list /proc/self/status 2>&1 | cut -f2 | tail -1)
	echo "outside=$(grep Cpus_allowed_list /proc/self/status | cut -f2) inside=$inside"; [ "$inside" = 0 ]; }
session run-cpuset run_cpuset
# UshaOS Setup (ADR 0007): autostarts at first login and offers the opt-in features;
# in the live session it must exit without opening or marking anything.
setup_ready() { local f n
	grep -qx 'Exec=ushaos-setup --first-run' /etc/xdg/autostart/ushaos-setup.desktop && test -x /usr/bin/ushaos-setup || return 1
	f=$(ushaos features) || return 1
	for n in $(sed -n 's/^offered=//p' /usr/lib/ushaos/image-edition); do
		echo "$f" | grep -q "^$n " || { echo "missing feature $n"; return 1; }; done
	echo "$f" | tr '\n' ' '; }
check setup-dialog setup_ready
setup_live_skip() { local home; home=$(getent passwd "$(session_user)" | cut -d: -f6)
	as_user env HOME="$home" ushaos-setup --first-run && test ! -e "$home/.config/ushaos/setup-done" && echo "skipped, no marker"; }
session setup-live-skip setup_live_skip
# ADR 0012: the launcher reads "Start". The label is in the user's Plasma layout.
start_label() { local f; f="$(getent passwd "$(session_user)" | cut -d: -f6)/.config/plasma-org.kde.plasma.desktop-appletsrc"
	grep -m1 '^menuLabel=Start$' "$f"; }
session start-label wait_for 90 start_label
# Backlog 60, 62: the launcher has no icon and the taskbar does not float. Read
# back from the running shell, the same interface start-label writes through.
panel_js='var o = []; panels().forEach(function (p) { p.widgets().forEach(function (w) { if (w.type == "org.kde.plasma.kickoff") {
	w.currentConfigGroup = ["General"]; o.push("icon=[" + w.readConfig("icon", "unset") + "] floating=" + p.floating); } }); }); print(o.join(";"));'
panel_style() { as_user busctl --user call org.kde.plasmashell /PlasmaShell org.kde.PlasmaShell evaluateScript s "$panel_js" |
	grep -o 'icon=\[\] floating=false'; }
session panel-style wait_for 90 panel_style
# Bundled Flathub apps (ADR 0019) are in the menu with their icons from the
# first login (backlog 68: HandBrake installed mid-session showed a blank icon).
flatpak_icons() { local e=/var/lib/flatpak/exports/share a n=0
	for a in $(flatpak list --system --app --columns=application 2>/dev/null); do
		[ -e "$e/applications/$a.desktop" ] || { echo "$a: no launcher"; return 1; }
		ls "$e"/icons/hicolor/*/apps/"$a".* >/dev/null 2>&1 || { echo "$a: no icon"; return 1; }
		n=$((n + 1)); done
	echo "$n apps, each with a launcher and an icon"
	[ "$n" -gt 0 ] || ! grep -qE '^features=.*\b(onlyoffice|handbrake|vscodium)\b' /usr/lib/ushaos/image-edition; }
check flatpak-icons flatpak_icons
# USHA VM ships in the image (ADR 0010). Hardware virtualization is reported,
# not required: without /dev/kvm, guests still run, emulated.
# Editions without USHA VM (Minima, Embedded) report that instead.
if grep -q '^features=.*\bvm\b' /usr/lib/ushaos/image-edition; then
check usha-vm sh -c 'command -v virt-manager >/dev/null && virsh --version >/dev/null &&
	ushaos features | grep -qx "vm on" && { [ -c /dev/kvm ] && echo "vm on, kvm" || echo "vm on, no /dev/kvm: guests run emulated"; }'
# Backlog 65: a VM is created, boots and is deleted with no manual step (no
# service to enable, no network to start, no group, no password), KVM or
# emulated. As root on the system connection (the stack, and its default
# network); as the desktop user on the user's own connection (ADR 0022).
vm_life() { # vm_life <connection-uri> [runner...]
	local uri=$1; shift
	"$@" sh -c 'c="virsh -q -c $1"; t=kvm; [ -r /dev/kvm ] && [ -w /dev/kvm ] || t=qemu
	x=$(mktemp)
	printf "<domain type=\"%s\"><name>ushaos-healthcheck</name><memory unit=\"MiB\">128</memory><os><type>hvm</type></os><devices><console type=\"pty\"/></devices></domain>" "$t" >"$x"
	$c destroy ushaos-healthcheck >/dev/null 2>&1; $c undefine ushaos-healthcheck >/dev/null 2>&1
	case $1 in *system) $c net-info default | grep -q "^Active: *yes" || { echo "default network inactive"; rm -f "$x"; exit 1; } ;; esac
	$c define "$x" >/dev/null && $c start ushaos-healthcheck >/dev/null && sleep 3 &&
	s=$($c domstate ushaos-healthcheck) && $c destroy ushaos-healthcheck >/dev/null &&
	$c undefine ushaos-healthcheck >/dev/null; r=$?; rm -f "$x"
	[ $r = 0 ] && echo "created, $s ($t), deleted on $1" && [ "$s" = running ]' _ "$uri"; }
check usha-vm-lifecycle vm_life qemu:///system
session usha-vm-user vm_life qemu:///session as_user
grep -q "qemu:///session" /usr/local/share/applications/virt-manager.desktop 2>/dev/null &&
	say "usha-vm-launcher ok opens qemu:///session" || { say "usha-vm-launcher FAIL not set to the user session"; fails=$((fails + 1)); }
else
check usha-vm sh -c 'echo "not in the $(sed -n "s/^profile=//p" /usr/lib/ushaos/image-edition) edition"'
fi
check edition sh -c 'p=$(sed -n "s/^profile=//p" /usr/lib/ushaos/image-edition) && ushaos plan --profile "$p" | grep -q "no changes" && echo "$p, plans empty"'
# Backlog 44: apply --confirm under real systemd. A drifted os-release mode makes
# a one-file transaction. Left unconfirmed, its timer rolls it back (the timer's
# default accuracy adds up to a minute); confirmed, the timer is gone and the fix
# stays. Live session only: the installed system is not changed by its check.
last_tx() { ushaos history | tail -1 | cut -d' ' -f1; }
commit_confirm() { local f=/etc/os-release t1 t2
	chmod 0600 "$f" && ushaos apply --confirm 1 --yes >/dev/null || { chmod 0644 "$f"; echo "apply --confirm failed"; return 1; }
	t1=$(last_tx)
	systemctl is-active --quiet "ushaos-confirm-$t1.timer" || { echo "no timer for $t1"; return 1; }
	wait_for 200 sh -c "ushaos history | grep -q '^$t1  rolled-back'" || { echo "$t1 not rolled back"; return 1; }
	[ "$(stat -c %a "$f")" = 600 ] || { echo "mode after rollback: $(stat -c %a "$f")"; return 1; }
	ushaos apply --confirm 1 --yes >/dev/null || { chmod 0644 "$f"; echo "second apply failed"; return 1; }
	t2=$(last_tx)
	ushaos confirm "$t2" | grep -qx "kept $t2" || { echo "confirm $t2 failed"; return 1; }
	! systemctl is-active --quiet "ushaos-confirm-$t2.timer" || { echo "timer for $t2 still active"; return 1; }
	[ "$(stat -c %a "$f")" = 644 ] && echo "$t1 rolled back unconfirmed; $t2 kept"; }
session commit-confirm commit_confirm
# The sample is built for x86_64 only (build-iso.sh leaves it out elsewhere).
sample=/usr/share/ushaos/samples/cli-hello.lexe
if [ -e "$sample" ] || [ "$(uname -m)" = x86_64 ]; then
	session lexe-sample-install as_user lexe install "$sample" --yes --trust
else
	say "lexe-sample-install skip (the sample targets x86_64; this is $(uname -m))"
fi
sample_run() { as_user lexe run org.lexe.examples.cli-tool -- 16 | grep -F "sqrt(16) = 4.000000"; }
session lexe-doctor as_user lexe doctor
if [ -e "$sample" ] || [ "$(uname -m)" = x86_64 ]; then session lexe-sample-run sample_run
else say "lexe-sample-run skip (no sample on $(uname -m))"; fi
if [ "$fails" -ne 0 ]; then  # enough context to diagnose from the serial log alone
	say "default target: $(systemctl get-default)"
	systemctl --failed --no-legend --plain 2>&1 | while read -r line; do say "failed unit: $line"; done
	journalctl -b -p err --no-pager -o short-monotonic 2>&1 | tail -40 | while read -r line; do say "err: $line"; done
fi
if [ "$fails" -eq 0 ]; then say "result PASS"; else say "result FAIL ($fails failed)"; fi
exit "$fails"
