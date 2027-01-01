# 0018: The live root image is compressed with zstd, not LZMA

Status: accepted, 2027-01-01 (Operation Second Boot, P0 installation speed).
Measured on the Precision worker (QEMU/KVM, 4 vCPU, 6 GB, Secure Boot):
ISO start to a healthy installed system 720 to 474 s.

## Context
Anaconda copies the live root file by file with rsync. Taking the copy apart
(INSTALL_PERFORMANCE.md, seventh and eighth measurements) showed that the
medium delivers the whole 4.06 GB image in 9 s, but reading every file
through the mounted image takes 251 s with one reader: the copy is bound by
decompressing Fedora's EROFS `lzma,level=6` on one CPU, the single reader
rsync imposes. rsync's own work costs about 15 s. Reading ahead with four
readers did not help (the pages are evicted before rsync reaches them).
lz4hc,12 was tried earlier and was slower; that result is still unexplained.

## Decision
`tools/image.py` sets `EROFS_COMPRESSION = "zstd,level=3"`, replacing
Fedora's `lzma,level=6` in the KIWI live descriptions' `erofscompression`
attribute (one counted edit, as before). Nothing else changes: same
packages, same installer, same rsync copy.

## Consequences
Measured (1d458d9 LZMA against the caab4d7 zstd build; the image inputs are
otherwise identical):

| | LZMA | zstd |
|---|---|---|
| Read every file, one reader | 251 s | 59 s |
| Anaconda copy stage | 325 s | 101 s |
| Anaconda run | 441 s | 216 s |
| ISO start to healthy installed system | 720 s | 474 s |
| Live kernel to desktop (UEFI) | 36.9 s | 27.9 s |
| ISO size | 4.06 GB | 4.71 GB |

- The install meets the directive's under-10-minute target in this VM
  (7.9 min); the 6-minute stretch is not met.
- The ISO is 16% (0.65 GB) larger: longer downloads and USB writes.
- UEFI, Secure Boot and basic graphics live boots pass every health check;
  the installed system passes, and the deferred rescue entry (ADR 0017) is
  still built. The F45 kernel (7.3) supports zstd EROFS.
- Physical hardware, Hyper-V and a human install are not yet tested with it.
- Reverting is one line: `EROFS_COMPRESSION = None` restores Fedora's LZMA.
