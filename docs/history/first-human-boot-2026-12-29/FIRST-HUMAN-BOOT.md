# Historical milestone 001: first human boot

On **29 December 2026, at about 02:37 EST (07:37 UTC)**, a person operated UshaOS for the first time. The founder started
the Server live ISO in a virtual machine, installed it to a virtual disk, restarted into the installed system and used it
until about 03:32 EST.

This was a development build in a virtual machine. It was not a release, a production-readiness result or a test on
physical hardware.

## The build

| Fact | Value | Basis |
|---|---|---|
| Git commit | `9b92b7c42602a150435a28537782a7c759710c16` | Verified, see below |
| Tag | `milestone/first-human-boot-2026-12-29` | Points at that commit |
| Branch at build time | `rapid-fire/experimental/iso` | Commit is on it; the build host's checkout was not inspected |
| Edition | Server | ISO file name |
| ISO | `UshaOS-server-live-x86_64.iso`, 5,975,382,016 bytes | Measured |
| SHA-256 | `c0c5d8e2b23858e3c3cccb6a29c75b92caab30c75855df5f848d10526e5294f7` | Measured; matches the supplied checksum |
| ISO written | about 01:35 to 01:41 EST | File times inside the ISO |
| Base | Fedora 45, KDE live image | `image/upstream.lock.json`; installer title |
| Live kernel | 7.3.11-300.fc45.x86_64 | Read from the kernel in the ISO |

**How the commit was verified.** UshaOS stamps its image-time transaction with the commit time. During the session UshaOS
Setup printed `reverting 20261229T003121000000Z-cc405cee903daa58`. Commit `9b92b7c` was made at 00:31:21 UTC on
29 December, and no other commit in the repository has that second. The hourly report for 07Z independently names
`9b92b7c` as the server build.

## What happened

1. The virtual machine started at about 02:37 EST, under UEFI with Secure Boot on.
2. The founder ran the installer. It reported "Successfully installed" by 03:03:42.
3. The machine restarted. The installed system reached a desktop session for first-time setup by about 03:05.
4. The founder created an account, signed in at about 03:07 and used the system for about 25 minutes.
5. The founder wrote feedback inside UshaOS, in a browser, and exported it from there.

Successes, failures and surprises are in [OBSERVATIONS.md](OBSERVATIONS.md). The minute-by-minute record is in
[RECORDING-INDEX.md](RECORDING-INDEX.md).

## What is missing

- **The first boot itself was not recorded.** The recordings begin at 02:58:02, about 21 minutes after the machine
  started. They do show the installed system's first boot.
- No system journal from the guest has been extracted.
- The virtual disk and Hyper-V's own logs still have to be copied to the archive.
- The build host's log, package list and SBOM for this ISO have not been collected.
- The founder's interview has not been held.

## Other files

[TIMELINE.md](TIMELINE.md) · [BUILD-MANIFEST.json](BUILD-MANIFEST.json) · [ARTIFACT-CHECKSUMS.sha256](ARTIFACT-CHECKSUMS.sha256) ·
[HARDWARE-ENVIRONMENT.md](HARDWARE-ENVIRONMENT.md) · [FOUNDER-INTERVIEW.md](FOUNDER-INTERVIEW.md)

The recordings, screenshots, the founder's notes in their original wording and the illustrated PDF report are private.
They are kept in the founder's archive and are identified here only by checksum.
