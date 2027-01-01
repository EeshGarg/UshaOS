# 0022: USHA VM runs in the user's own session

Status: accepted, 2027-01-01 (owner: "go with your recommendations"). Backlog 65.

## Context
At the second human boot, USHA VM didn't work out of the box. The image already enabled libvirt's
sockets and the default network. But virt-manager opens the system connection (`qemu:///system`), and
Fedora makes a non-root user enter the admin password for it through polkit. The founder joined the
`libvirt` group by hand. Letting admins skip the prompt would make every process they run
root-equivalent through libvirt.

## Decision
- virt-manager opens the user's own connection, `qemu:///session`, by default (the GNOME Boxes model). It
  needs no privilege, no group and no prompt. VMs and disks live in the user's home.
- Networking is user-mode (passt or slirp): guests reach the network outward, and the host can't reach
  them. The system connection stays available in virt-manager, behind Fedora's prompt, for bridged
  networking.
- Set as a system-wide GSettings default in the `vm` feature, journaled: `ushaos apply --disable vm` and
  `ushaos revert` remove it. A user's own virt-manager settings still win.

## Consequences
- VMs on the system connection are not visible in the session connection, and the other way round.
- The boot health check still tests the system stack as root, and now also tests creating, booting and
  deleting a VM as the desktop user on `qemu:///session`.
