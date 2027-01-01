#!/bin/bash
# Runs inside the image chroot from the Fedora descriptions' config.sh.
# The image is the edition's Chameleon profile applied through the normal,
# journaled path, so a booted system's first `ushaos plan` is empty.
set -euo pipefail
# The edition (ADR 0013) and its features come from tools/image.py, which
# also put their packages into the image definition.
edition=/usr/lib/ushaos/image-edition
profile=$(sed -n 's/^profile=//p' "$edition")
read -r -a names <<<"$(sed -n 's/^features=//p' "$edition")"
[ -n "$profile" ] || { echo "UshaOS: no edition in $edition" >&2; exit 1; }
echo "UshaOS: applying the $profile profile (hardware-neutral; features: ${names[*]:-none})"
args=(--no-hardware)
feat=(--profile "$profile")
for f in "${names[@]}"; do feat+=(--enable "$f"); done
ushaos "${args[@]}" plan "${feat[@]}"
# Every package to install must already come from the image definition: no
# network dnf install from inside the build chroot. Removing the profile's
# Fedora alternatives (ADR 0019) is expected and goes through the journal, as
# do the bundled Flathub apps (the build has network; their remote is pinned).
ushaos "${args[@]}" plan "${feat[@]}" --json | python3 -c '
import json, sys
acts = json.load(sys.stdin)["actions"]
rpm = lambda a: [p for p in a["packages"] if not p.startswith("flatpak:")]
pk = [a for a in acts if (a["op"] == "install" and rpm(a)) or (a["op"] == "remove" and a.get("unneeded_only"))]
sys.exit(f"image definition is missing packages: {pk}" if pk else 0)'
# Bundled Flathub apps take English translations only: the chroot has no
# locale, so Flatpak took every language (Third Boot build: ~28,000 Locale
# files, a large part of the install copy). Unset afterwards, so an installed
# system follows its own language on the next Flatpak update.
command -v flatpak >/dev/null && flatpak config --system --set languages "en"
ushaos "${args[@]}" apply "${feat[@]}" --yes
command -v flatpak >/dev/null && flatpak config --system --unset languages
ushaos "${args[@]}" plan | grep -q "no changes"  # bare plan: the applied profile
# Boot entries written when the image's kernel was installed predate the
# identity and say "Fedora Linux" (Third Boot identity check, backlog 67).
# Later kernels take the name from /etc/os-release on their own.
name=$(. /etc/os-release && echo "$NAME")
for e in /boot/loader/entries/*.conf; do
	[ -e "$e" ] && sed -i "s/^title Fedora Linux /title $name /" "$e"
done
# Bytecode that validates by source hash, not mtime, so rebuilds match.
python3 -m compileall -q -f --invalidation-mode checked-hash /usr/lib/ushaos
# Usha+A, I opens the AI launcher. kglobalaccel registers application shortcuts
# only from the user's own kglobalshortcutsrc (measured: an /etc/xdg entry alone
# is ignored), so every new user starts with it from /etc/skel; /etc/xdg keeps
# the documented default.
mkdir -p /etc/skel/.config
printf '[services][ushaos-ai.desktop]\n_launch=Meta+A, I\n' >/etc/skel/.config/kglobalshortcutsrc
# Usha+Tab opens the Overview, as Win+Tab opens Task View on Windows. Plasma's
# default sends it to "walk through activities", which few users have set up.
# Format: active shortcuts (tab-separated), default, friendly name.
# Usha+Up and Usha+Shift+Up maximize (owner, second human boot: Usha+Shift+Up
# works where Usha+Up is often taken). Plasma gives Meta+Up to quick tiling to
# the top, so that binding moves to none; Meta+PgUp, KWin's default, stays.
printf '\n[kwin]\nOverview=Meta+W\tMeta+Tab,Meta+W,Toggle Overview\nWindow Maximize=Meta+PgUp\tMeta+Up\tMeta+Shift+Up,Meta+PgUp,Maximize Window\nWindow Quick Tile Top=none,Meta+Up,Quick Tile Window to the Top\n\n[plasmashell]\nnext activity=none,Meta+Tab,Walk through activities\n' \
	>>/etc/skel/.config/kglobalshortcutsrc
# Ctrl+Shift+Esc opens System Monitor, as it opens Task Manager on Windows;
# Plasma's own Ctrl+Esc stays.
printf '\n[services][org.kde.plasma-systemmonitor.desktop]\n_launch=Ctrl+Esc\tCtrl+Shift+Esc\n' \
	>>/etc/skel/.config/kglobalshortcutsrc
if command -v kwriteconfig6 >/dev/null; then
	kwriteconfig6 --file /etc/xdg/kglobalshortcutsrc --group services --group ushaos-ai.desktop \
		--key _launch "Meta+A, I"
else
	printf '\n[services][ushaos-ai.desktop]\n_launch=Meta+A, I\n' >>/etc/xdg/kglobalshortcutsrc
fi
# Text-only branding (ADR 0012): Breeze itself ships the installer's icon as
# Fedora's logo (org.fedoraproject.AnacondaInstaller). /usr/local/share comes
# first in XDG_DATA_DIRS, so a same-named link there shows Breeze's generic
# install icon instead. No artwork is added and no packaged file changes.
for theme in breeze breeze-dark; do
	icons=/usr/local/share/icons/$theme/apps/48
	mkdir -p "$icons"
	ln -sfn /usr/share/icons/breeze/apps/48/system-software-install.svg \
		"$icons/org.fedoraproject.AnacondaInstaller.svg"
done
test -e /usr/local/share/icons/breeze/apps/48/org.fedoraproject.AnacondaInstaller.svg
# Presets (/usr/lib/systemd/*-preset/80-ushaos.preset) keep these enabled
# even if presets are re-applied later; enable now as well, and prove it.
systemctl enable ushaos-healthcheck.service
systemctl --global enable lexe-integrate.service
systemctl is-enabled ushaos-healthcheck.service
systemctl enable ushaos-rescue-image.timer
systemctl is-enabled ushaos-rescue-image.timer
