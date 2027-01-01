# Human boots

Every boot of UshaOS operated by a person. Automated boots are in the reports and `docs/editions.md`.

| # | Date | Build | Where | Result | Record |
|---|---|---|---|---|---|
| 1 | 2026-12-29 02:37 EST | Server, `9b92b7c` (tag `milestone/first-human-boot-2026-12-29`), ISO c0c5d8e2… | Hyper-V Gen 2, Secure Boot, on the Precision | Installed and used about 25 minutes; defects in backlog 49-52 | [first-human-boot-2026-12-29](first-human-boot-2026-12-29/FIRST-HUMAN-BOOT.md) |
| 2 | 2027-01-01 00:42 EST | Desktop, `1d458d9`, ISO 3c02198c… (Operation Second Boot image, LZMA) | Hyper-V, 10 vCPU, 10 GB (founder) | Installed in about 6 min 30 s and used about 50 minutes; a definite improvement; defects in backlog 60-72 | [second-human-boot-2027-01-01](second-human-boot-2027-01-01/SECOND-HUMAN-BOOT.md) |

## Reproduce boot 1

1. Get the archived ISO (SHA-256 above; it is kept, not rebuilt over) or rebuild from the tag with
   `USHAOS_EDITION=server tools/build-iso.sh` in a disposable Fedora 45 container (package repositories are not pinned,
   so a rebuild can differ).
2. Create a Hyper-V Generation 2 VM, Secure Boot template "Microsoft UEFI Certificate Authority", 4 CPUs, 6 GB fixed
   memory, 40 GB dynamic disk, Default Switch, booting the ISO (the demos `test-in-hyperv.ps1` launcher does this).
3. Install to the virtual disk, restart, complete first-time setup, then run UshaOS Setup.
