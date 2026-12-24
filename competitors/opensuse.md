# openSUSE (Kalpa, Tumbleweed, Leap 16.1)
- **Base:** Kalpa is Plasma on read-only MicroOS; Tumbleweed rolls; Leap 16.1
  (Nov 2026) adds an immutable mode chosen at install time.
  Sources: [Kalpa](https://get.opensuse.org/kalpa), [Phoronix](https://www.phoronix.com/news/openSUSE-Leap-16.1-RC), [AlternativeTo](https://alternativeto.net/news/2026/11/opensuse-leap-16-1-adds-immutable-mode-and-plasma-6-6/)
- **Rollback:** the strongest of the ten. A btrfs snapshot for every update,
  `transactional-update rollback`, and booting into a snapshot from GRUB.
- **Installer:** Agama replaces YaST (UNVERIFIED).
- **For UshaOS:** optional snapper snapshots around apply as a second layer
  beside the journal. Our docs should show that UshaOS reaches "back to stock"
  without forcing immutability.
