# Parallelism and concurrency audit

Owner directive 2026-12-24 and MrManager's audit criteria: a concurrency
change needs a measured baseline, a real opportunity, before/after numbers,
a bounded model and tests. Stay sequential where that is faster or more
reliable. Numbers below are measured; anything else says "unknown".

## Product (`ushaos`)
| Operation | Measured | Decision |
|-----------|----------|----------|
| Planning, 3000 installed packages | < 0.5 s per plan (`tests/test_core.py` performance guard) | Sequential. Nothing to gain. |
| Apply/rollback | Dominated by dnf; one transaction at a time is a correctness requirement (exclusive lock) | Sequential by design. dnf already downloads in parallel. |
| Hardware probe | A handful of subprocess calls; not measured separately (unknown) | Measure before changing. |

## Engineering (CI, `iso` workflow; GitHub-hosted runner, 4 vCPU, 16 GB)
| Step | Measured (two green runs, 2026-12-24) | Decision |
|------|-------------|----------|
| ISO build (KIWI in a container) | 20 and 32 min before the included apps; 42.5 min with them (run 51556912902, 2033 packages) | Profiled from the timestamped log: packing the root into the dracut live ISO (erofs, erofs-utils 1.9.4) 23m21s; package install 9 min; KIWI rpm verification metadata 2m04s; our rootfs manifest 2m03s (258,543 entries); ISO creation 1m08s. Measured (run 51574590223, usr/lib64 8.1 GB, Fedora's lzma level 6, -Efragments, 1 MiB clusters, 4 CPUs): 1 worker 2391 s, mkfs.erofs default 882 s, --workers=4 878 s, identical output size. The default already uses every CPU, so KIWI's call is already parallel: **rejected, no gain**. The remaining levers change the image (compression level or algorithm, a Fedora choice) or need a bigger runner (not free). The build stays as it is. |
| Boot test, UEFI | 0 to 1 min | Rejected parallelizing with the Secure Boot boot: it would save at most about 1 min while running two 4-vCPU guests on a 4-vCPU runner. |
| Boot test, Secure Boot | 0 to 1 min | as above |
| Install and update test | 7 to 9 min | Sequential by nature (live boot, install, installed boot, update, reboot). |
| Unit/property suite | about 2 s in CI | Sequential; parallel runners already split Ubuntu, Windows and Fedora jobs. |

## Coordinator
The development workstation coordinates only (RAM at most 70% while workers
have room); suites and builds run in CI. No UshaOS job is eligible for MrLAN
workers yet (Windows npm jobs only).
