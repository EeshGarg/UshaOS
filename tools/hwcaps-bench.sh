#!/usr/bin/env bash
# ADR 0008 step 2 measurement, for a DISPOSABLE Fedora container (CI). Never on a workstation.
# Rebuilds xz's liblzma from Fedora's own source RPM twice, with Fedora's flags (control)
# and with -march=x86-64-v3 added, then times xz on one corpus with each library,
# interleaved. Also checks that the loader picks the tuned copy from glibc-hwcaps.
set -euo pipefail
[[ -f /run/.containerenv || -f /.dockerenv ]] || { echo "refusing: run only in a disposable container" >&2; exit 2; }
grep -qw avx2 /proc/cpuinfo || { echo "SKIP: this CPU is below x86-64-v3; nothing to measure"; exit 0; }
dnf -y -q install rpm-build cpio dnf5-plugins >/dev/null
work="$(mktemp -d)"; cd "$work"
dnf -q download --srpm xz
srpm="$(ls xz-*.src.rpm)"; dnf -y -q builddep "$srpm" >/dev/null
base="$(rpm -E '%{optflags}')"
for v in control v3; do
  extra=""; [[ $v == v3 ]] && extra=" -march=x86-64-v3"
  rpmbuild --rebuild --nocheck --define "_topdir $work/$v" --define "optflags $base$extra" "$srpm" >"$v.log" 2>&1 \
    || { tail -30 "$v.log"; exit 1; }
  mkdir -p "lib-$v"; (cd "lib-$v" && rpm2cpio "$work/$v"/RPMS/x86_64/xz-libs-[0-9]*.rpm | cpio -idm --quiet)
done
echo "xz: $srpm; control flags: $base"
# The loader must choose the tuned copy from glibc-hwcaps on a v3 CPU (the shipping mechanism).
mkdir -p /usr/lib64/glibc-hwcaps/x86-64-v3
cp -a lib-v3/usr/lib64/liblzma.so.5* /usr/lib64/glibc-hwcaps/x86-64-v3/
ldconfig  # the loader finds hwcaps copies through ld.so.cache; shipping must run it too
ldd "$(command -v xz)" | grep liblzma | tee ldd.txt
grep -q glibc-hwcaps/x86-64-v3 ldd.txt || { echo "FAIL: loader did not pick the hwcaps copy" >&2; exit 1; }
rm -rf /usr/lib64/glibc-hwcaps/x86-64-v3; ldconfig
# Corpus: the first 96 MiB of a tar of /usr (binaries and text), identical for both runs.
tar -cf - /usr/lib64 /usr/share/doc 2>/dev/null | head -c 100663296 > corpus || true
python3 - "$work" <<'PY'
import os, statistics, subprocess, sys, time
work = sys.argv[1]; corpus = os.path.join(work, "corpus")
xz = subprocess.run(["sh", "-c", "command -v xz"], capture_output=True, text=True).stdout.strip()
def run(v, args, stdin):
    env = dict(os.environ, LD_LIBRARY_PATH=os.path.join(work, f"lib-{v}/usr/lib64"))
    with open(stdin, "rb") as f:
        t = time.perf_counter()
        subprocess.run([xz, *args], stdin=f, stdout=subprocess.DEVNULL, env=env, check=True)
        return time.perf_counter() - t
subprocess.run(f"{xz} -6 -T1 -c {corpus} > {corpus}.xz", shell=True, check=True)
results = {}
for name, args, src in (("compress -6", ["-6", "-T1", "-c"], corpus), ("decompress", ["-d", "-T1", "-c"], corpus + ".xz")):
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
