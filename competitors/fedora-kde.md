# Fedora KDE Plasma Desktop (our base)
- **Base:** mutable Fedora, releases about every 6 months. Fedora 44 brought
  Plasma 6.6, Plasma Login Manager by default (upgraded systems keep SDDM)
  and the Plasma Setup first-boot wizard; Anaconda skips the stages Plasma
  Setup covers.
  Sources: [release notes](https://docs.fedoraproject.org/nn/fedora/latest/release-notes/desktop/), [Plasma Login Manager change](https://fedoraproject.org/wiki/Changes/PlasmaLoginManager), [Phoronix](https://phoronix.com/news/fedora-44-beta)
- **Rollback:** btrfs is possible but there are no snapshots by default;
  `dnf history` undo is limited. Kinoite (atomic KDE) has rpm-ostree rollback.
- **Apps:** Flathub can be enabled; RPM Fusion is third-party; no proprietary
  codecs.
- **Firewall:** firewalld zones, no per-app control.
- **For UshaOS:** reuse Plasma Setup rather than build a rival first-run UI;
  hook the profile selector in after it. Track the Fedora 45 rebase and how the
  login manager behaves on upgrade.
