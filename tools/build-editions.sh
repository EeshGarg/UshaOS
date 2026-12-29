#!/bin/bash
# Build edition ISOs one after another, each in its own disposable privileged
# Fedora container (tools/build-iso.sh). Runs as root on a Linux build host
# with Podman: a CI runner, a worker, or the owner-approved Podman VM on the
# coordinator (owner, 2026-12-27). Not on the workstation's own OS.
#
#   tools/build-editions.sh <src-checkout> <out-dir> [edition ...]
#
# An edition whose ISO already exists for the checkout's commit is skipped.
# CMAKE_BUILD_PARALLEL_LEVEL (default 3) caps the .LEXE compile jobs: with
# nproc jobs, a 4 GiB VM ran out of memory.
set -uo pipefail
[ "$(id -u)" = 0 ] || { echo "run as root on the build host" >&2; exit 2; }
src=$(cd "$1" && pwd); out=$(mkdir -p "$2" && cd "$2" && pwd); shift 2
editions=("$@")
[ ${#editions[@]} -gt 0 ] || editions=(server minima absolute network embedded desktop)
# A worker snapshot passes its real commit (see build-iso.sh); else ask git.
if [ -n "${USHAOS_SOURCE_COMMIT:-}" ]; then commit=${USHAOS_SOURCE_COMMIT:0:7}
else commit=$(git -c safe.directory="$src" -C "$src" rev-parse --short HEAD); fi
status=0
for e in "${editions[@]}"; do
	dir=$out/$commit/$e
	if ls "$dir"/UshaOS-"$e"-live-*.iso >/dev/null 2>&1; then echo "== $e: already built for $commit"; continue; fi
	mkdir -p "$dir"
	rm -rf "$dir/kiwi-build"  # a failed run leaves its root behind; KIWI refuses to reuse it
	echo "== $e: building $commit ($(date -u +%H:%MZ))"
	start=$(date +%s)
	podman run --rm --network host --privileged -v /dev:/dev -v "$src:/src:ro" -v "$dir:/out" \
		-e USHAOS_DISPOSABLE_BUILD=1 -e USHAOS_EDITION="$e" -e USHAOS_SOURCE_COMMIT -e USHAOS_SOURCE_EPOCH \
		-e CMAKE_BUILD_PARALLEL_LEVEL="${CMAKE_BUILD_PARALLEL_LEVEL:-3}" \
		registry.fedoraproject.org/fedora:45 bash /src/tools/build-iso.sh /out >"$dir/build.log" 2>&1
	rc=$?
	echo "== $e: exit $rc after $(( ($(date +%s) - start) / 60 )) min"
	if [ "$rc" = 0 ]; then
		rm -rf "$dir/kiwi-build"  # the ISO, SHA256SUMS and manifests stay
		# Backlog 48: the SBOM is part of every build, made and validated in a
		# disposable container like the build itself; a build without one fails.
		podman run --rm --network host -v "$src:/src:ro" -v "$dir:/out" registry.fedoraproject.org/fedora:45 \
			bash -c 'dnf -y -q install python3 >/dev/null && bash /src/tools/sbom-check.sh /out/packages.txt /out/ushaos-commit.txt /out/sbom' \
			>"$dir/sbom.log" 2>&1
		if grep -q "PASS: SBOM validates" "$dir/sbom/validation.txt" 2>/dev/null; then
			echo "== $e: SBOM $(cat "$dir/sbom/sbom-summary.txt")"
		else
			status=1; echo "== $e: SBOM FAILED"; tail -20 "$dir/sbom.log"
		fi
	else
		status=1; tail -20 "$dir/build.log"
	fi
done
exit $status
