# CachyOS
- **Base:** Arch, rolling. The reference point for CPU-tuned packages.
  Source: [cachyos.org](https://www.cachyos.org)
- **Tuned builds:** separate repositories for x86-64-v3, v4 and znver4; a
  script detects the CPU. The wiki claims 5–20% for v3; Phoronix benchmarked
  v3 and v4.
  Sources: [wiki](https://wiki.cachyos.org/features/optimized_repos/), [Phoronix](https://www.phoronix.com/review/cachyos-x86-64-v3-v4/1)
- **Other:** Calamares or a CLI installer; btrfs with snapper (UNVERIFIED);
  BORE-scheduler kernel (UNVERIFIED).
- **For UshaOS (backlog 29):** detect the CPU level and offer tuning; never
  force it and never fork Fedora's repositories. Publish reproducible
  benchmarks before claiming any speed-up.
