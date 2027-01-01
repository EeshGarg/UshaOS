# 0019: Third Boot defaults, Docker, and what Chameleon means

Status: accepted, 2027-01-01 (owner answers after the second human boot).

## Context
The founder's second boot postmortem (docs/history/second-human-boot-2027-01-01)
says UshaOS ships Fedora's choices and then asks the user to install
UshaOS's own; that the Fedora alternatives to chosen apps must go; and that
Chameleon was built as edition layering when it is meant to be switching
desktop environments.

## Decision
1. **Defaults are installed, not offered.** The desktop image ships Brave
   Origin, VLC, qBittorrent, VSCodium, Vim, 7-Zip, Docker, Git, ONLYOFFICE and
   a display brightness control. UshaOS Setup is for optional software only.
   They are **bundled in the ISO** (owner, 2027-01-01): Brave Origin's RPM
   from Brave's repository with the pinned signing keys, and the ONLYOFFICE,
   VSCodium and HandBrake Flatpaks with their runtimes, all added at build
   time, so an install needs no network. This reverses ADR 0007's rule that
   Brave is never bundled. Expected cost: the ISO grows by roughly 1-1.5 GB.
   Mechanism: the four are the desktop profile's default features
   (`ushaos apply --disable NAME` still takes one away). `tools/image.py`
   turns each dnf repository an enabled feature writes into a KIWI
   repository that verifies packages with the same pinned keys; the Flatpaks
   install through the journal in the build chroot from the pinned Flathub
   remote.
2. **Removed from the default install** (owner): Firefox; LibreOffice; the KDE
   PIM suite (KMail, Kontact, KOrganizer, KAddressBook, Akregator and their
   connectors); the card and puzzle games (KPatience, KMahjongg, KMines);
   NeoChat, Qrca, KMouth, Dragon Player and Elisa (VLC covers video and
   music); the Fedora-branded tools (Fedora Media Writer, Fedora Account
   Settings). Shared libraries and desktop dependencies stay; each removal is
   checked against what still requires it.
   They are the desktop profile's `packages.remove`, applied through the
   journal at image build like everything else the profile does, so `ushaos
   revert` reinstalls them; the boot health check (`chameleon-converged`)
   fails if a removal took anything the profile installs.
   Two more Fedora-branded items were found in the image's file list and
   follow the same rule: `plasma-welcome-fedora` (Fedora pages in the Welcome
   Center) is removed, and a journaled drop-in stops the "Fedora Flatpaks"
   remote being added at boot, so Discover lists Flathub only.
3. **Docker is Fedora's `moby-engine`** (with the `docker` CLI), from Fedora's
   own repositories: no third-party repository.
4. **Chameleon is desktop-environment switching.** `ushaos desktop
   kde|gnome|i3` downloads the chosen environment on demand, switches the
   login session, keeps the user's files and settings, and can be undone.
   Switching between editions (Desktop, Server, Minima, Embedded, Network,
   Absolute) moves to its own command, `ushaos edition`. They may share the
   transaction journal; their interfaces and tests stay separate.

## Consequences
- The ISO changes size (more apps in, several suites out); measured at the
  next build.
- `ushaos revert` still returns to plain Fedora, which brings Fedora's
  defaults back.
- The current `ushaos profiles`/`plan` profile layering is renamed in the
  docs as edition management; Chameleon's new command is designed before it
  is built (backlog 69).
