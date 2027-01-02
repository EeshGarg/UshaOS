#!/bin/bash
# Build the UshaOS live ISO from pinned upstream sources.
# Runs as root inside a disposable, privileged Fedora container (CI). Never on
# a workstation: it installs build tooling and needs loop/mount privileges.
#
#   USHAOS_DISPOSABLE_BUILD=1 [USHAOS_EDITION=server] tools/build-iso.sh <output-dir>
set -euo pipefail
[ "${USHAOS_DISPOSABLE_BUILD:-}" = 1 ] || { echo "refusing: set USHAOS_DISPOSABLE_BUILD=1 in a disposable build container" >&2; exit 2; }
[ -f /run/.containerenv ] || [ -f /.dockerenv ] || { echo "refusing: not inside a container" >&2; exit 2; }
[ "$(id -u)" = 0 ] || { echo "refusing: needs root inside the container" >&2; exit 2; }

repo=$(cd "$(dirname "$0")/.." && pwd)
out=$(mkdir -p "$1" && cd "$1" && pwd)
work=${USHAOS_WORK:-/var/tmp/ushaos-iso}
lock() { python3 "$repo/tools/image.py" lock "$1"; }
rm -rf "$work" && mkdir -p "$work"

echo "== build tooling"
dnf -y -q install python3 git kiwi kiwi-systemdeps distribution-gpg-keys \
	cmake ninja-build gcc-c++ make pkgconf-pkg-config gtk3-devel libsodium-devel

fetch() { # fetch <dir> <url> <commit>: exact commit or fail
	git init -q "$1" && git -C "$1" fetch -q --depth 1 "$2" "$3" && git -C "$1" checkout -q FETCH_HEAD
	[ "$(git -C "$1" rev-parse HEAD)" = "$3" ] || { echo "pinned commit mismatch for $2" >&2; exit 1; }
}
fetch "$work/desc" "$(lock kiwi_descriptions.url)" "$(lock kiwi_descriptions.commit)"
fetch "$work/lexe" "$(lock lexe.url)" "$(lock lexe.commit)"

echo "== .LEXE runtime $(lock lexe.version) at $(lock lexe.commit)"
cmake -S "$work/lexe" -B "$work/lexe-build" -G Ninja -DCMAKE_BUILD_TYPE=Release -DLEXE_BUILD_GUI=ON >/dev/null
cmake --build "$work/lexe-build" --target lexe lexe-ui lexe-builder
stage=$work/lexe-stage
install -Dm755 -t "$stage/usr/bin" "$work/lexe-build/lexe" "$work/lexe-build/lexe-ui" "$work/lexe-build/lexe-builder"
install -Dm644 "$work/lexe/packaging/lexe-builder.desktop" "$stage/usr/share/applications/lexe-builder.desktop"
# GTK 3 uses the desktop's file chooser (the KDE dialog, through the portal)
# only in a sandbox or with GTK_USE_PORTAL=1; otherwise Lexe Builder drew
# GTK's own folder window on KDE (first human boot, backlog 54).
sed -i 's|^Exec=lexe-builder|Exec=env GTK_USE_PORTAL=1 lexe-builder|' "$stage/usr/share/applications/lexe-builder.desktop"
grep -q '^Exec=env GTK_USE_PORTAL=1 lexe-builder' "$stage/usr/share/applications/lexe-builder.desktop" \
	|| { echo "lexe-builder.desktop: Exec line not as expected" >&2; exit 1; }
install -Dm644 "$work/lexe/LICENSE" "$stage/usr/share/licenses/lexe/LICENSE"

# The sample's lexe.json declares x86_64 only (and its Makefile pins
# -march=x86-64): on other architectures it is left out rather than built
# into a package that would misstate its architecture.
if [ "$(uname -m)" = x86_64 ]; then
	echo "== .LEXE sample, signed with a throwaway key (an unknown publisher, by design)"
	sample=$work/lexe/$(lock lexe.sample)
	make -s -C "$sample"
	key=$(mktemp -d)/sample-key.json
	"$work/lexe-build/lexe" keygen "$key" >/dev/null
	# .LEXE writes <out>.partial and renames it; it does not create the folder.
	install -d "$stage/usr/share/ushaos/samples"
	"$work/lexe-build/lexe" build "$sample" -o "$stage/usr/share/ushaos/samples/cli-hello.lexe" --key "$key" >/dev/null
	rm -rf "$(dirname "$key")"
else
	echo "== .LEXE sample skipped: it declares x86_64 only, this build is $(uname -m)"
fi

# Reproducible-builds convention: timestamps UshaOS writes come from its commit.
# Only UshaOS's own step gets it: KIWI 11.1.31 in SOURCE_DATE_EPOCH mode crashes
# seeding the erofs UUID from Fedora's empty live-root label (backlog 18).
# A worker snapshot has no history (its job makes a local commit), so the job
# passes the real commit and its commit time; a git checkout needs neither.
src_commit=${USHAOS_SOURCE_COMMIT:-$(git -c safe.directory="$repo" -C "$repo" rev-parse HEAD)}
epoch=${USHAOS_SOURCE_EPOCH:-$(git -c safe.directory="$repo" -C "$repo" log -1 --format=%ct)}
[[ $src_commit =~ ^[0-9a-f]{40}$ ]] || { echo "UshaOS commit must be 40 hex digits: $src_commit" >&2; exit 1; }
[[ $epoch =~ ^[0-9]+$ ]] || { echo "UshaOS commit time must be an integer: $epoch" >&2; exit 1; }
echo "== assemble UshaOS description"
SOURCE_DATE_EPOCH=$epoch python3 "$repo/tools/image.py" assemble "$work/desc" "$stage"

echo "== kiwi $(kiwi-ng --version 2>&1 | head -1)"
cd "$work/desc"
# Same invocation as upstream's kiwi-build, minus its --color-output flag,
# which this KIWI release rejects. Labels come from Fedora's own generator.
read -r -a iso_args <<<"$(./scripts/fedora-live-iso-label-generator UshaOS.kiwi KDE-Desktop-Live --output-kiwi-args)"
kiwi-ng --type=iso --profile=KDE-Desktop-Live --kiwi-file=UshaOS.kiwi system build \
	--description "$work/desc" --target-dir "$out/kiwi-build" "${iso_args[@]}"

iso=$(find "$out/kiwi-build" -maxdepth 1 -name '*.iso' | head -1)
[ -n "$iso" ] || { echo "no ISO produced" >&2; exit 1; }
edition=${USHAOS_EDITION:-desktop}  # ADR 0013; tools/image.py validates it
name=UshaOS-$edition-live-$(uname -m).iso  # x86_64 or aarch64: the build is native
mv "$iso" "$out/$name"
find "$out/kiwi-build" -maxdepth 1 -name '*.packages' -exec cp {} "$out/packages.txt" \;
(cd "$out" && sha256sum "$name" >SHA256SUMS)
cp "$repo/image/upstream.lock.json" "$out/"
# Provenance is a release deliverable: the checkout is mounted read-only and
# owned by another user, which git refuses unless that directory is allowed.
echo "$src_commit" >"$out/ushaos-commit.txt"
[ -s "$out/ushaos-commit.txt" ] || { echo "could not record the UshaOS commit" >&2; exit 1; }
# Evidence for reproducibility work: compare two builds with `image.py rootfs-diff`.
root="$out/kiwi-build/build/image-root"
if [ -d "$root" ]; then python3 "$repo/tools/image.py" rootfs-manifest "$root" "$out/rootfs-manifest.tsv.gz"
else echo "no KIWI image-root: rootfs manifest skipped"; fi
rm -rf "$out/kiwi-build"
echo "== done"; cat "$out/SHA256SUMS"
