# 0010: USHA VM is KVM/libvirt with a KDE front end, not a new hypervisor

Status: accepted, 2026-12-24 (step 1 implemented)

## Context
The 2026-12-24 directive asks for "USHA VM": a VMware-style layout on GNU
internals (QEMU/KVM). The real failure it fixes: VirtualBox and VMware
Workstation need out-of-tree kernel modules (`vboxdrv`, `vmmon`, `vmnet`).
Under UEFI Secure Boot these refuse to load until the user signs them and
enrolls a key (MOK), and they break on kernel updates. KVM is part of the
kernel Fedora already signs, so it works under Secure Boot, which UshaOS
verifies in CI.

Front ends, checked 2026-12-24:
- virt-manager: mature, in Fedora. GTK, with one window per VM rather than a
  library with tabs.
- GNOME Boxes: simple, GTK.
- [Karton](https://github.com/KDE/karton): KDE's own libvirt manager (Qt,
  Kirigami), from GSoC 2025, packaged in Fedora. Its README warns that it is
  early development and "will likely break existing virtual machines".

## Decision
1. **Feature `vm`** (opt-in): Fedora's `qemu-kvm`, `libvirt` and
   `virt-manager`. Journaled and reversible like every other feature. No
   hypervisor work of our own.
2. **KDE front end:** Karton becomes the default once it declares a stable
   release. Until then, virt-manager is the reliable fallback.
3. **The "VMware layout"** (a library sidebar with tabbed consoles) is
   contributed to Karton upstream rather than built as a UshaOS fork. Doctrine:
   take proven FOSS work instead of reinventing it.

## Consequences
- Nothing to sign and no kernel modules of our own: Secure Boot keeps working.
- Verification: the live container applies and rolls back `vm`. Starting a
  guest needs nested virtualization in CI, which is the open part of backlog
  27.

## Status check, 2026-12-24
- Karton: no stable release. The upstream README still warns that it is in
  early development and may break existing VMs. Fedora packages a pre-1.0
  snapshot (`karton` 0.1^20251110 in Rawhide), so it would need no
  third-party repository when it is ready. It stays out of the default
  install until upstream declares it stable.
- Guest boot verified in live CI: after the `vm` feature is applied, the
  installed QEMU boots a guest under KVM (`tools/vm-guest-check.sh`, CI
  df5fe40).

## In the image (owner decision, 2026-12-27)
USHA VM now ships in the live ISO and in installs made from it. The image
build turns on the `vm` feature through the normal journaled apply, and
`tools/image.py` puts its packages in the image. Before this it was opt-in
only.
- `ushaos switch` or `ushaos revert` removes it like any feature.
- First seen on screen in ISO 52054373109: virt-manager showed a guest
  running under KVM inside the test VM.
- The health check `usha-vm` reports whether `/dev/kvm` is present. Without
  it, guests still run, emulated, so it is not a failure.
