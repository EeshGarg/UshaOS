# 06. Server, Network, Embedded, Minima and Absolute (Q0501–Q0600)

## Server

Q0501. Who is Server for first: home labs, small businesses, or data centres?
A:

Q0502. Should Server aim to replace Proxmox VE for your own use? On what hardware?
A:

Q0503. Which Proxmox features matter most: VM management, containers (LXC), clustering, backups, ZFS, or the web UI?
A:

Q0504. Should Server manage LXC containers like Proxmox, or only Podman and VMs?
A:

Q0505. Should Server use libvirt for VMs (as USHA VM does), so desktop and server share one stack?
A:

Q0506. Should Server's web UI be Cockpit with its Machines and Podman plugins, extended by UshaOS?
A:

Q0507. Should Server support clustering several machines? From the first release, or later?
A:

Q0508. Should live migration of VMs between hosts be a target?
A:

Q0509. Should high availability (automatic VM restart on another host) be a target?
A:

Q0510. Should Server include Ceph or another distributed storage system?
A:

Q0511. Should Server offer ZFS (with the licence caveats), or stay with Btrfs, LVM and XFS?
A:

Q0512. Should Server include NAS features (Samba, NFS shares) like TrueNAS?
A:

Q0513. Should Server manage disks, pools and shares from the browser?
A:

Q0514. Should Server include a backup server (for example Proxmox Backup Server's ideas, restic, Borg)?
A:

Q0515. Should Server back up VMs automatically on a schedule by default?
A:

Q0516. Should GPU passthrough be configurable from the web UI?
A:

Q0517. Should Server support SR-IOV and vGPU where hardware allows?
A:

Q0518. Should Server include monitoring (Prometheus, Grafana) by default, or as an option?
A:

Q0519. Should Server include log collection (Loki, journald forwarding)?
A:

Q0520. Should Server include an app catalogue (one-click Nextcloud, Jellyfin, Home Assistant) like Unraid or TrueNAS?
A:

Q0521. If an app catalogue, should apps run as Podman containers, VMs, or both?
A:

Q0522. Should Server include Kubernetes (k3s or MicroShift)?
A:

Q0523. Should Server include software-defined networking (Open vSwitch)?
A:

Q0524. Should automated deployment use Kickstart, Ignition, cloud-init, Ansible, or several?
A:

Q0525. Should Server be headless by default, with no local GUI?
A:

Q0526. Should Server's web UI work on phones?
A:

Q0527. Should Server have an LTS update policy different from the desktop's?
A:

Q0528. Should Server updates require an explicit maintenance window?
A:

Q0529. Should Server support live kernel patching?
A:

Q0530. Should Server be certified or tested on specific hardware vendors (Dell, HP, Supermicro)?
A:

Q0531. Will a physical machine be available for Server testing, or should all Server testing be in VMs and CI?
A:

Q0532. Should Server and the flagship share USHA VM's guest library and formats?
A:

Q0533. Should Server import VMs from Proxmox, VMware ESXi and Hyper-V?
A:

Q0534. Should Server offer a Proxmox migration tool?
A:

## Network

Q0535. Which networking product should Network compete with first: OpenWrt (home routers), pfSense/OPNsense (firewalls), or VyOS (routers)?
A:

Q0536. Should Network run on consumer routers (which usually need OpenWrt, not Fedora), or only on x86 and ARM boxes?
A:

Q0537. If consumer routers are a target, should Network be based on OpenWrt instead of Fedora?
A:

Q0538. Should Network's firewall be nftables with firewalld, or a dedicated firewall stack?
A:

Q0539. Should Network include intrusion detection (Suricata)?
A:

Q0540. Should Network include a DNS filter (for example Pi-hole or AdGuard Home)?
A:

Q0541. Should Network's VPN be WireGuard, OpenVPN, IPsec, or all?
A:

Q0542. Should Network support multi-WAN failover and load balancing from the first release?
A:

Q0543. Should Network have a web UI first, with CLI second?
A:

Q0544. When should Network development start, in months from now?
A:

## Embedded

Q0545. What embedded device do you most want UshaOS on first (Raspberry Pi kiosk, industrial PC, other)?
A:

Q0546. Should Embedded be built with Fedora IoT's image tools, or with Yocto/Buildroot?
A:

Q0547. Should Embedded support over-the-air updates with automatic rollback?
A:

Q0548. Should Embedded use a read-only root filesystem by default?
A:

Q0549. Should Embedded include a hardware watchdog setup by default?
A:

Q0550. Should Embedded include a real-time kernel option?
A:

Q0551. Should Embedded expose GPIO through a GUI or web page?
A:

Q0552. Should Embedded provide a kiosk mode (one app full screen)?
A:

Q0553. Should Embedded support device fleets with central management?
A:

Q0554. How long must an Embedded release be supported (years)?
A:

Q0555. Should Embedded devices phone home for updates by default, or only pull when told?
A:

Q0556. Which hardware will be available for Embedded testing?
A:

## Minima

Q0557. What idle RAM target should Minima aim for (for example under 200 MB)?
A:

Q0558. What disk-size target should Minima aim for (for example under 2 GB)?
A:

Q0559. Should Minima keep SELinux enabled, even though it costs memory?
A:

Q0560. Should Minima keep systemd, or consider a lighter init (as Alpine and Void do)?
A:

Q0561. Should Minima keep NetworkManager, or use systemd-networkd?
A:

Q0562. Should Minima include the `ushaos` tool and its journal (needs Python)?
A:

Q0563. If Python is too heavy for Minima, may parts of `ushaos` be rewritten in a compiled language?
A:

Q0564. Should Minima include `dnf5` only, without Discover or PackageKit?
A:

Q0565. Should Minima include Flatpak?
A:

Q0566. Should Minima's optional GUI install with one command (`ushaos apply --enable gui`)?
A:

Q0567. Should Minima support old BIOS machines (no UEFI)?
A:

Q0568. Should Minima boot from USB as a portable system (like Puppy Linux)?
A:

Q0569. Should Minima run entirely from RAM as an option (like Tiny Core)?
A:

Q0570. Should Minima include zram swap (Fedora's default)?
A:

Q0571. Should Minima be the base for Embedded, so they share a footprint?
A:

Q0572. Which old or low-powered machines will be used to test Minima?
A:

Q0573. Should Minima publish its measured idle RAM and disk size on every release?
A:

Q0574. Should Minima be measured against specific competitors (Alpine, Debian netinst)? Which?
A:

## Absolute

Q0575. Should Absolute's installer ask which capabilities to activate, or activate nothing until used?
A:

Q0576. Should Absolute include Server's web UI on a desktop machine?
A:

Q0577. Should Absolute include Network's routing features on a desktop?
A:

Q0578. Should Absolute include every app from the flagship plus every opt-in app (Brave, ONLYOFFICE, VSCodium, HandBrake)?
A:

Q0579. Should Absolute include third-party proprietary apps (for example Steam, Discord) if their licences allow?
A:

Q0580. Should Absolute include all compatibility layers (Wine, Waydroid, Darling) installed?
A:

Q0581. How should Absolute decide which services run at boot: a fixed list, usage learning, or user choice?
A:

Q0582. Should Absolute show users a "capability map" of what is installed, active and dormant?
A:

Q0583. Should Absolute's ISO be one image, even if very large (over 10 GB)?
A:

Q0584. Should Absolute offer a network installer that downloads capabilities on demand instead?
A:

Q0585. Should Absolute be the edition used for the demo ISO in future?
A:

Q0586. Should Absolute have a measured idle-RAM limit (for example no more than the flagship plus 10%)?
A:

## Across editions

Q0587. Should every edition have a measurable "definition of done" before its first release? Who signs it off?
A:

Q0588. Should every edition have its own CI image build from day one, or only when it is near release?
A:

Q0589. Should editions share one SBOM process (as the flagship's SPDX SBOM does now)?
A:

Q0590. Should every edition be reproducible bit-for-bit?
A:

Q0591. Should editions be signed with a UshaOS key once a release identity exists?
A:

Q0592. Should edition ISOs be published on GitHub Releases, a website, or mirrors?
A:

Q0593. Should editions be announced together or one at a time?
A:

Q0594. Should there be a public capability matrix on a website?
A:

Q0595. Should edition names be translated in other languages?
A:

Q0596. Should each edition have its own default hostname (for example ushaos-server)?
A:

Q0597. Should each edition have a different default user experience at the console (motd, banner)?
A:

Q0598. Should the "edition" concept appear in `ushaos` commands (for example `ushaos edition switch server`), or stay "profile"?
A:

Q0599. Should edition switching be allowed between architectures (it can't, technically, without reinstall)? How should the GUI explain that?
A:

Q0600. Which edition would you personally run every day after the flagship?
A:
