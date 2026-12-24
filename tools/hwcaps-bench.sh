#!/usr/bin/env bash
# ADR 0008 step 2 measurement, for a DISPOSABLE Fedora container (CI). Never on a workstation.
# Usage: hwcaps-bench.sh [xz|zstd|lz4]. Rebuilds the candidate's library from Fedora's own
# source RPM twice, with Fedora's flags (control) and with -march=x86-64-v3 added, then times
# its command-line tool on one corpus with each library, interleaved. Also checks that the
# loader picks the tuned copy from glibc-hwcaps.
set -euo pipefail
[[ -f /run/.containerenv || -f /.dockerenv ]] || { echo "refusing: run only in a disposable container" >&2; exit 2; }
grep -qw avx2 /proc/cpuinfo || { echo "SKIP: this CPU is below x86-64-v3; nothing to measure"; exit 0; }
cand="${1:-xz}"
case "$cand" in  # source package, library package, soname, tool, compress args, decompress args
  xz)   libpkg=xz-libs;  so=liblzma.so.5;  tool=xz;   cargs="-6 -T1 -c"; dargs="-d -T1 -c" ;;
  zstd) libpkg=libzstd;  so=libzstd.so.1;  tool=zstd; cargs="-3 -T1 -c"; dargs="-d -c" ;;
  lz4)  libpkg=lz4-libs; so=liblz4.so.1;   tool=lz4;  cargs="-1 -c";     dargs="-d -c" ;;
  *) echo "unknown candidate $cand" >&2; exit 2 ;;
esac
dnf -y -q install rpm-build cpio dnf5-plugins "$tool" >/dev/null
work="$(mktemp -d)"; cd "$work"
dnf -q download --srpm "$cand"
srpm="$(ls "$cand"-[0-9]*.src.rpm)"; dnf -y -q builddep "$srpm" >/dev/null
base="$(rpm -E '%{optflags}')"
for v in control v3; do
  extra=""; [[ $v == v3 ]] && extra=" -march=x86-64-v3"
  rpmbuild --rebuild --nocheck --define "_topdir $work/$v" --define "optflags $base$extra" "$srpm" >"$v.log" 2>&1 \
    || { tail -30 "$v.log"; exit 1; }
  mkdir -p "lib-$v"; (cd "lib-$v" && rpm2cpio "$work/$v"/RPMS/x86_64/"$libpkg"-[0-9]*.rpm | cpio -idm --quiet)
done
echo "$cand: $srpm; control flags: $base"
# The loader must choose the tuned copy from glibc-hwcaps on a v3 CPU (the shipping mechanism).
mkdir -p /usr/lib64/glibc-hwcaps/x86-64-v3
cp -a lib-v3/usr/lib64/"$so"* /usr/lib64/glibc-hwcaps/x86-64-v3/
ldconfig  # the loader finds hwcaps copies through ld.so.cache; shipping must run it too
ldd "$(command -v "$tool")" | grep "${so%%.so*}" | tee ldd.txt || true
grep -q glibc-hwcaps/x86-64-v3 ldd.txt || { echo "FAIL: loader did not pick the hwcaps copy" >&2; exit 1; }
rm -rf /usr/lib64/glibc-hwcaps/x86-64-v3; ldconfig
# Corpus: the first 96 MiB of a tar of /usr (binaries and text), identical for both runs.
tar -cf - /usr/lib64 /usr/share/doc 2>/dev/null | head -c 100663296 > corpus || true
python3 - "$work" "$tool" "$cargs" "$dargs" <<'PY'
import os, statistics, subprocess, sys, time
work, tool, cargs, dargs = sys.argv[1], sys.argv[2], sys.argv[3].split(), sys.argv[4].split()
corpus = os.path.join(work, "corpus")
binpath = subprocess.run(["sh", "-c", f"command -v {tool}"], capture_output=True, text=True).stdout.strip()
def run(v, args, stdin):
    env = dict(os.environ, LD_LIBRARY_PATH=os.path.join(work, f"lib-{v}/usr/lib64"))
    with open(stdin, "rb") as f:
        t = time.perf_counter()
        subprocess.run([binpath, *args], stdin=f, stdout=subprocess.DEVNULL, env=env, check=True)
        return time.perf_counter() - t
with open(corpus + ".z", "wb") as out, open(corpus, "rb") as src:
    subprocess.run([binpath, *cargs], stdin=src, stdout=out, check=True)
results = {}
for name, args, src in ((f"{tool} {' '.join(cargs)}", cargs, corpus), (f"{tool} {' '.join(dargs)}", dargs, corpus + ".z")):
    times = {"control": [], "v3": []}
    for _ in range(7):  # interleaved, so runner drift hits both
        for v in ("control", "v3"):
            times[v].append(run(v, args, src))
    c, t = statistics.median(times["control"]), statistics.median(times["v3"])
    gain = (c - t) / c * 100
    results[name] = gain
    print(f"{name}: control median {c:.3f}s, v3 median {t:.3f}s, gain {gain:+.1f}% "
          f"(control {min(times['control']):.3f}-{max(times['control']):.3f}s, v3 {min(times['v3']):.3f}-{max(times['v3']):.3f}s)")
best = max(results.values())
print("VERDICT:", "keep (>= 5% on a named workload)" if best >= 5 else "drop (< 5%)")
PY
