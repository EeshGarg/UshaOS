# Usha OS editions

The six editions share one core (ADR 0013). Each edition is a profile in
`manifests/profiles/` that extends the shared `base`. Each edition builds
its own live ISO with
`USHAOS_EDITION=<id> tools/build-iso.sh`, or with all of them in turn
through `tools/build-editions.sh`.

Every edition can change with `ushaos switch <profile>`, and every
edition returns to plain Fedora with `ushaos revert`. A bare `ushaos plan`
plans against the applied edition.

## Editions

| Edition | Profile | Extends | Adds | USHA VM |
|---|---|---|---|---|
| Usha OS (flagship) | `desktop` | base | KDE apps, media, local AI, toolchains | on in the image |
| Server | `server` | desktop | Cockpit (machines, Podman, storage, network), Podman, firewalld, tuned | on by default |
| Network | `network` | server | FRR, WireGuard, nftables, tcpdump, iperf3, mtr, ethtool, nmap, Wireshark | on by default |
| Absolute | `absolute` | network, embedded | everything above; every offline capability enabled | on by default |
| Minima | `minima` | base | nothing: the smallest UshaOS layer | not offered |
| Embedded | `embedded` | minima | dtc, picocom, minicom, U-Boot tools, i2c-tools, libgpiod, OpenOCD | not offered |

## Capability matrix

Legend: **V** verified (CI or local evidence named), **I** implemented but
not yet verified for that edition, **P** planned, **–** not part of the
edition.

| Capability | desktop | server | network | absolute | minima | embedded |
|---|---|---|---|---|---|---|
| Profile plans and applies in a fixture | V | V | V | V | V | V |
| Bare `plan` follows the applied profile | V | V (test_cli) | I | I | I | I |
| Image carries the profile's packages | V | V (test_image) | V | V | V | V |
| Live ISO builds | V (CI 52063566882) | V (a11bf84, Precision) | V (a11bf84) | V (a11bf84) | V (a11bf84) | V (a11bf84) |
| Live boot under UEFI, Secure Boot, basic graphics | V (a11bf84, Precision) | V (a11bf84) | V (a11bf84) | V (a11bf84) | V (a11bf84) | V (a11bf84) |
| Install to disk and update | V | P | P | P | P | P |
| USHA VM (KVM/libvirt) | V | I | I | I | – | – |
| Cockpit browser administration | – | I | I | I | – | – |
| Live dnf apply, empty re-plan, rollback | V (live CI) | V (vmsmoke 12-28) | V (vmsmoke) | V (vmsmoke) | V (vmsmoke) | V (vmsmoke) |
| Boot health rollback (ADR 0014) | I | I | I | I | I | I |
| Automatic updates with a reboot window (opt-in) | – | V apply/rollback (vmsmoke f029bb1); timer run unverified | I | I | – | – |
| `ushaos revert` to plain Fedora | V (live CI) | I | I | I | I | I |
| aarch64 build and boot | V (TCG, Secure Boot) | P | P | P | P | P |
| Usha Continuity (KDE Connect) | P | P | P | P | – | – |
| Measured idle RAM, disk, boot time | boot time V | P | P | P | P | P |

## Honest limits today
- Every edition's live ISO uses Fedora's KDE live base. Fedora publishes
  live images only for desktop spins, and the planner targets Fedora KDE.
  - Minima is therefore the smallest UshaOS *layer*, not a small OS.
  - A smaller base, such as a non-graphical live image, is an owner
    question.
- Embedded is a workstation for embedded development. Images for the
  boards themselves (aarch64, U-Boot) come later.
- Network gathers the tools an appliance starts from. Per the mandate, the
  appliance itself is architecture work.
- Absolute enables only what works offline. Flathub and third-party apps
  stay one click away in UshaOS Setup, because the image build has no
  network.
