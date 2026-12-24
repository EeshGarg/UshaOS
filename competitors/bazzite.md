# Bazzite (Universal Blue)
- **Base:** Fedora Atomic (bootc/OCI image, rpm-ostree). Desktop images moved
  to Fedora 44 in late April 2026 (kernel 6.19, Plasma 6.6, GNOME 50); handheld
  images lagged by months.
  Sources: [GamingOnLinux](https://www.gamingonlinux.com/2026/04/bazzite-linux-44-lands-for-desktop-gamers-and-its-a-big-release/), [TechPowerUp](https://www.techpowerup.com/348636/bazzite-staggers-fedora-44-roll-out-desktops-first-handheld-users-to-wait)
- **Rollback:** image rollback through the previous boot entry.
- **Gaming:** a Steam Big Picture (gamescope) session; Waydroid.
- **Apps:** Flathub first (Bazaar store), Homebrew, Distrobox; codecs included.
- **NVIDIA:** separate `-nvidia` and `-nvidia-open` images; Secure Boot through
  MOK (UNVERIFIED).
- **Gaps:** no per-app network control, no bundled AI, no CPU-tuned builds
  (UNVERIFIED).
- **For UshaOS:** a gaming-session Chameleon profile only if there is a real
  requirement. Our journaled driver apply can be reversed on a live system,
  which an image-based system cannot do in place.
