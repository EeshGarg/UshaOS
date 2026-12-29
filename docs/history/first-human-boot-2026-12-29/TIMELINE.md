# Timeline

Times are EST (UTC-5). "Git" means the commit history, "ISO" the image, "host" the computer running the virtual machine,
and "recording" the founder's screen recordings.

## Before the boot

| When | Event | Source |
|---|---|---|
| Before 22 Dec 2026 | Conception. Not documented in this repository; a question for the founder's interview | None |
| 22 Dec, 20:01 | First commit | Git `6955cd1` |
| 22 to 23 Dec | Foundation: planned, journaled and reversible changes on Fedora (ADR 0001, 0004) | Git |
| 23 Dec, 09:01 | Live ISO pipeline on a pinned Fedora 45 base (ADR 0005) | Git `59b5d9d` |
| 23 Dec | .LEXE ships natively (ADR 0006) | Git |
| 23 Dec, 14:42 | Automated boot verified under UEFI and Secure Boot | Git `7a7f67f` |
| 23 Dec, 22:04 | Automated install to disk verified in a VM | Git `c0bc097` |
| 24 Dec, 01:03 | Installed system verified under Secure Boot, before and after an update | Git `37f6c2b` |
| 24 Dec | Wider scope (ADR 0007); basic graphics mode; USHA VM guest boot; device list | Git |
| 26 Dec | Text-only branding, a Start menu and a demo ISO decided (ADR 0012) | Git `3a4ccae` |
| By 28 Dec | Six editions sharing one core (ADR 0013) | Git |
| 28 Dec, 05:25 | An earlier Server ISO, from `8f00f0a`, passed its UEFI boot check | Git `f64ea50` |
| 28 Dec, 19:31 | Commit `9b92b7c`, the source of this build; the 276th commit in its history | Git |

## The night of the boot, 29 December 2026

| When | Event | Source |
|---|---|---|
| 01:35 to 01:41 | ISO written | ISO |
| 02:01 | The project report says this build's automated boots are still in progress | `reports/2026-12-29T07Z.md` |
| 02:37:16 | **Virtual machine starts: first human-operated boot** | Hyper-V log |
| 02:37:31 | Hyper-V reports that an operating system booted | Hyper-V log |
| About 02:42 | The guest answers on the network while the installation writes to disk | Host |
| 02:58:02 | First recording starts; the installer is at "Installing boot loader" | Recording |
| 02:59:40 | Main recording starts | Recording |
| By 03:03:42 | "Successfully installed" | Recording |
| 03:04:43 | The guest restarts after the installation | Hyper-V log |
| 03:04:48 | Hyper-V reports the first boot of the installed system | Hyper-V log |
| About 03:05 to 03:07 | First-time setup and account creation | Recording |
| About 03:07 | First sign-in | Recording |
| About 03:17 to 03:26 | The founder writes feedback inside UshaOS | Recording |
| About 03:32 | The founder leaves the VM window | Recording |
| 03:33:45 | Recording ends | Recording |
| 03:36:18 | Virtual machine shut down on the founder's request; its disk is kept | Hyper-V log |

At the time of the boot, this exact ISO's automated Secure Boot and basic graphics results were not known to the authors
of this record.
