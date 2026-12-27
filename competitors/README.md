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

## Edition takeaways
- **Network / Server: commit-confirm.** VyOS reverts a change unless you
  confirm within a time limit (default 10 minutes). Add `ushaos apply
  --confirm <minutes>` backed by the journal (docs.vyos.io CLI page).
- **Embedded: health-check rollback.** greenboot's required/wanted check split
  and boot-attempt limit are the model. Ship one health-check unit that calls
  journal rollback, without requiring rpm-ostree (github.com/fedora-iot/greenboot).
- **Server: first-boot provisioning and update windows.** Ignition applies a
  config once; Zincati offers weekly maintenance windows. Offer an idempotent
  re-appliable profile and a reboot-window policy (coreos.github.io pages).
- **Minima: footprint targets.** Alpine states a minimal install of about
  130 MB and an 8 MB container. Publish our own measured size and idle RAM
  beside it; do not move to musl.
- **Network: GUI over one config store.** LuCI/UCI show the value of a single
  staged-then-committed config. Build a KDE module over the profile file.
- **Absolute: generations.** NixOS makes every state a selectable generation.
  Expose journal states as browsable generations with diffs and pruning.
- **Not adoptable:** rpm-ostree notes its focus is shifting to bootc and dnf5,
  and image-based updates conflict with the mutable dnf model. Revisit only if
  an owner decision records it.
- **Gaps in this research:** Fedora docs and openwrt.org blocked automated
  fetches; claims from those sites are marked UNVERIFIED in each file.
