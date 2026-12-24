# Competitors

One file per competitor. Researched 2026-12-24 with web search only; no
official pages fetched. Items marked UNVERIFIED come from background knowledge
or a single aggregator. Confirm against the project's own site before relying
on them. Add to these notes often.

## Takeaways for UshaOS
- **Rollback is our lane.** openSUSE (snapshots), Bazzite (image rollback) and
  Mint (Timeshift) have it. Fedora KDE, Kubuntu, Nobara and Zorin do not by
  default. `ushaos revert` to plain Fedora, on a mutable system, is the pitch.
  It needs public evidence.
- **Secure Boot is a common weak spot** (Nobara reportedly unsupported).
  UshaOS has a CI-verified Secure Boot install and update. Publish it.
- **NVIDIA:** competitors use separate images (Bazzite, Pop!_OS) or one ISO
  (Nobara). Keep one ISO, add a safe-graphics boot entry (Mint does this), and
  install the driver as a journaled, reversible apply.
- **CPU-tuned builds** are mainstream only on CachyOS. Detect and report the
  x86-64 level first. Benchmark reproducibly before claiming any speed-up.
  Never fork Fedora's repositories.
- **Per-app network control:** none of the ten offers it beyond Flatpak
  permissions or zone firewalls. This is a real gap (backlog 28).
- **Fedora 44 facts to track:** Plasma Login Manager by default, Plasma Setup
  first-boot wizard. UshaOS's profile selector should hook in after Plasma
  Setup, not compete with it.
