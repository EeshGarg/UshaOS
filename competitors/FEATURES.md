# Competitor features UshaOS lacks (backlog 75)

Drawn from the notes in this folder (2027-01-01). Claims marked UNVERIFIED there stay unverified here.
"Fix" is the doctrine test: a feature must fix a real failure of Linux, Windows or macOS. Rows are in
priority order. The top rows have backlog items.

| # | Competitor | Feature UshaOS lacks | How UshaOS matches or beats it | State |
|---|---|---|---|---|
| 1 | Linux Mint (Timeshift), openSUSE (snapper) | A whole-system restore point before every update, visible and routine | btrfs snapshot of the root before each dnf transaction, using Fedora's snapper and dnf5's actions plugin (no fork). Listed beside `ushaos history`. The journal still undoes UshaOS's own changes exactly. Snapshots cover everything else | backlog 80 |
| 2 | ChromeOS Flex | "Boot the USB and see whether this PC works" before installing | The live health check already measures graphics, network, sound, Secure Boot and KVM. A "Check this PC" launcher on the live desktop shows the result in plain words | backlog 81 |
| 3 | Bazzite | Distrobox: other distributions' apps in containers | Fedora packages distrobox. Add it to the defaults, beside Docker (moby-engine), so any distribution's package runs without touching the host | backlog 82 (owner: defaults list) |
| 4 | Zorin OS 18.1 | Detects Windows installers and offers how to run them | .LEXE covers this. Link `.exe`/`.msi` to a helper that names the route (.LEXE, USHA VM), without duplicating .LEXE's runtime | proposed |
| 5 | Pop!_OS | Hybrid-GPU switching | Fedora's switcheroo-control and Plasma's "Run on dedicated GPU" menu entry. Verify both on a hybrid laptop before claiming it | proposed (needs hardware) |
| 6 | Linux Mint, Bazzite | Media codecs at install | Fedora's repositories exclude patent-encumbered codecs. Third-party repositories need an owner decision (ADR rule) | owner decision |
| 7 | Kubuntu 26.04 | TPM-backed disk encryption | A future ADR with firmware warnings. Anaconda offers LUKS today | proposed |
| 8 | CachyOS | CPU-tuned packages | Backlog 29: measured per library, kept only above noise | open (backlog 29) |
| 9 | Bazzite | A Steam Big Picture (gamescope) session | Only with a concrete requirement (ADR 0007). It would be a Chameleon session (ADR 0020) | not started |

Already matched: a safe-graphics boot entry (Mint; basic graphics mode, tested each build), commit-confirm auto-revert
(VyOS; `ushaos apply --confirm`), health-check rollback (greenboot; ADR 0014), and automatic updates with a
reboot window (Fedora CoreOS; Server's auto-updates feature).
