# 0008: Machine-tuned builds stay on Fedora's packages

Status: accepted, 2026-12-24 (step 1 implemented; step 2 measured on liblzma: no gain, not shipped)

## Context
The 2026-12-24 directive asks for builds tuned to the machine, with a generic
fallback. CachyOS does this with separate repositories of packages rebuilt for
x86-64-v3, v4 and Zen 4. Its wiki claims 5–20% for v3, and independent
benchmarks are mixed (`competitors/cachyos.md`). Replacing Fedora's packages
would break the "preserve Fedora upstream" rule and `ushaos revert`.

glibc already offers a mechanism that needs no replacement repository. The
loader looks in `/usr/lib64/glibc-hwcaps/x86-64-v{2,3,4}/` before the generic
library directory, and uses a library there only when the CPU supports that
level. Every machine keeps the generic library as its fallback.

## Decision
1. **Detect and report.** `ushaos hardware` reports the cumulative
   capabilities `cpu.level.x86-64-v2`, `-v3` and `-v4`, taken from the CPU
   flags as the x86-64 psABI defines them. Detection only: nothing changes.
2. **Tune only where a measurement shows a gain.** A candidate library is
   rebuilt from Fedora's own source RPM for the detected level and installed
   into its `glibc-hwcaps` directory as a journaled, reversible action.
   - Fedora's package is never replaced. Rollback and `revert` delete the
     tuned copy, and the generic library is in place throughout.
   - The rebuild runs in a disposable container in CI, never on the user's
     machine during apply.
   - It ships only with a reproducible benchmark showing at least a 5% gain on
     a named workload. Without that, it stays on an experimental branch.

## Consequences
- No speed claims until step 2 has a measurement. Missing measurements are
  reported as unknown.
- A CPU that cannot run the tuned code cannot load it: the loader skips that
  directory, which is the generic fallback the directive requires.
- Kernel and whole-distribution rebuilds are out of scope. A tuned kernel
  would put boot at risk, which is the opposite of the doctrine.

## Measurement 1: liblzma (xz 5.8.3-2.fc45), 2026-12-24
`tools/hwcaps-bench.sh` in CI (`bench` workflow, run 51617273690, GitHub
ubuntu-latest runner, Fedora 45 container). Two rebuilds of Fedora's own
source RPM: Fedora's flags (control) and the same flags plus
`-march=x86-64-v3`. xz timed on one 96 MiB corpus (a tar of `/usr`),
single-threaded, 7 interleaved runs each, medians:

| Workload | Control | x86-64-v3 | Gain |
|---|---|---|---|
| `xz -6 -T1` compress | 32.526 s | 33.088 s | -1.7% |
| `xz -d -T1` decompress | 0.953 s | 0.944 s | +0.9% |

Both are inside the run-to-run spread, so the tuned build is not shipped.
The mechanism itself works: after `ldconfig`, `ldd xz` resolves
`/lib64/glibc-hwcaps/x86-64-v3/liblzma.so.5.8.3`. Without `ldconfig` the
loader keeps the generic copy, so a shipping action must refresh
`ld.so.cache` on apply and on rollback.

The next candidate needs a named workload where the compiler can vectorize
hot loops that the library does not already dispatch at runtime. Libraries
with their own CPU dispatch (zlib-ng, libjpeg-turbo, x264, OpenSSL) are
excluded, because they already use the wider instructions.
