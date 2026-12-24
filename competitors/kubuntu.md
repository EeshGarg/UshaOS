# Kubuntu
- **Base:** mutable Ubuntu. 26.04 LTS shipped 2026-04-23 with Plasma 6.6,
  Wayland only, supported to April 2029. Ubuntu 26.04 defaults to sudo-rs and
  offers TPM-backed disk encryption.
  Sources: [release notes](https://kubuntu.org/news/kubuntu-26-04-release-notes/), [OMG Ubuntu](https://www.omgubuntu.co.uk/2026/04/ubuntu-26-04-lts-changes-since-24-04)
- **Rollback:** none by default (UNVERIFIED); Timeshift is available.
- **Apps:** apt plus Snap; Flatpak optional.
- **Installer:** Calamares.
- **For UshaOS:** consider TPM disk encryption in a future ADR, with firmware
  warnings. Differentiate on rollback.
