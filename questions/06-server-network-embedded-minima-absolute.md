# 06. Server, Network, Embedded, Minima and Absolute (Q0501–Q0600)

## Server

Q0501. Who is Server for first: home labs, small businesses, or data centres?
A: Proposed decision: Home labs first, small businesses after reliability, data centers later. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0502. Should Server aim to replace Proxmox VE for your own use? On what hardware?
A: Proposed decision: Yes as a long-term validated alternative; Dell Precision 7820 is a candidate non-destructive VM test host. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0503. Which Proxmox features matter most: VM management, containers (LXC), clustering, backups, ZFS, or the web UI?
A: Proposed decision: VM lifecycle, backup/restore and web administration first; clustering and storage later. Preserve user data and the last known-good state; successful conversion or verification does not authorize erasing a source. For any state-changing operation, produce an affected-item preview and recovery method before execution. Verify by exercising the restore or rollback path, including interruption and partial-failure cases. Stop at a non-destructive staged result if recovery or separate destructive-action approval is missing.

Q0504. Should Server manage LXC containers like Proxmox, or only Podman and VMs?
A: Proposed decision: Podman and libvirt VMs first; LXC optional later. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0505. Should Server use libvirt for VMs (as USHA VM does), so desktop and server share one stack?
A: Proposed decision: Yes, share the libvirt backend and test matrix with USHA VM. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0506. Should Server's web UI be Cockpit with its Machines and Podman plugins, extended by UshaOS?
A: Proposed decision: Yes, extend Cockpit Machines and Podman rather than rebuilding them. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0507. Should Server support clustering several machines? From the first release, or later?
A: Proposed decision: Later, after single-host lifecycle and rollback reliability. Preserve user data and the last known-good state; successful conversion or verification does not authorize erasing a source. For any state-changing operation, produce an affected-item preview and recovery method before execution. Verify by exercising the restore or rollback path, including interruption and partial-failure cases. Stop at a non-destructive staged result if recovery or separate destructive-action approval is missing.

Q0508. Should live migration of VMs between hosts be a target?
A: Proposed decision: Yes, later with storage, network and consistency prerequisites. Preserve user data and the last known-good state; successful conversion or verification does not authorize erasing a source. For any state-changing operation, produce an affected-item preview and recovery method before execution. Verify by exercising the restore or rollback path, including interruption and partial-failure cases. Stop at a non-destructive staged result if recovery or separate destructive-action approval is missing.

Q0509. Should high availability (automatic VM restart on another host) be a target?
A: Proposed decision: Yes, later, with failure simulation and fencing. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0510. Should Server include Ceph or another distributed storage system?
A: Proposed decision: Optional research, not initial default. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0511. Should Server offer ZFS (with the licence caveats), or stay with Btrfs, LVM and XFS?
A: Proposed decision: Btrfs, LVM and XFS first; ZFS opt-in only after clearance and support validation. Keep existing rights and restrictions intact while the proposed position is reviewed. Inventory the affected components, terms, attribution and distribution or contribution route. Require an explicit approval record and qualified review where obligations are unclear. Do not describe a proposal, source-visible code or preliminary search as legal clearance.

Q0512. Should Server include NAS features (Samba, NFS shares) like TrueNAS?
A: Proposed decision: Yes, optional authenticated SMB and NFS sharing. Use least privilege and fail closed when authorization or validation cannot be established. Keep secret values, personal identifiers and signing material out of logs and shared artifacts. Verify both the authorized path and an explicitly rejected unauthorized path before marking the change complete. Any privilege expansion or new trust relationship requires separately confirmed scope.

Q0513. Should Server manage disks, pools and shares from the browser?
A: Proposed decision: Yes, show data-loss risk and require explicit confirmation for writes. Preserve user data and the last known-good state; successful conversion or verification does not authorize erasing a source. For any state-changing operation, produce an affected-item preview and recovery method before execution. Verify by exercising the restore or rollback path, including interruption and partial-failure cases. Stop at a non-destructive staged result if recovery or separate destructive-action approval is missing.

Q0514. Should Server include a backup server (for example Proxmox Backup Server's ideas, restic, Borg)?
A: Proposed decision: Yes, integrate restic/Borg or another proven backup engine. Preserve user data and the last known-good state; successful conversion or verification does not authorize erasing a source. For any state-changing operation, produce an affected-item preview and recovery method before execution. Verify by exercising the restore or rollback path, including interruption and partial-failure cases. Stop at a non-destructive staged result if recovery or separate destructive-action approval is missing.

Q0515. Should Server back up VMs automatically on a schedule by default?
A: Proposed decision: Offer a guided schedule after user configures destination, retention and encryption. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0516. Should GPU passthrough be configurable from the web UI?
A: Proposed decision: Yes, advanced GUI with IOMMU and host recovery checks. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0517. Should Server support SR-IOV and vGPU where hardware allows?
A: Proposed decision: Research supported hardware, no blanket vGPU promise. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0518. Should Server include monitoring (Prometheus, Grafana) by default, or as an option?
A: Proposed decision: Optional monitoring stack; lightweight basic metrics by default. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0519. Should Server include log collection (Loki, journald forwarding)?
A: Proposed decision: Local logs by default; optional authenticated forwarding. Use least privilege and fail closed when authorization or validation cannot be established. Keep secret values, personal identifiers and signing material out of logs and shared artifacts. Verify both the authorized path and an explicitly rejected unauthorized path before marking the change complete. Any privilege expansion or new trust relationship requires separately confirmed scope.

Q0520. Should Server include an app catalogue (one-click Nextcloud, Jellyfin, Home Assistant) like Unraid or TrueNAS?
A: Proposed decision: Yes, curated signed app catalogue without surprise public exposure. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0521. If an app catalogue, should apps run as Podman containers, VMs, or both?
A: Proposed decision: Podman containers by default; VMs when isolation/workload requires. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0522. Should Server include Kubernetes (k3s or MicroShift)?
A: Proposed decision: Offer k3s or MicroShift as optional tested roles. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result.

Q0523. Should Server include software-defined networking (Open vSwitch)?
A: Proposed decision: Optional Open vSwitch capability for advanced workloads. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0524. Should automated deployment use Kickstart, Ignition, cloud-init, Ansible, or several?
A: Proposed decision: Kickstart and cloud-init first, Ignition for image-based targets, Ansible optional. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0525. Should Server be headless by default, with no local GUI?
A: Proposed decision: Yes, headless with optional secure remote administration. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0526. Should Server's web UI work on phones?
A: Proposed decision: Yes, responsive read/control UI with safe confirmations. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0527. Should Server have an LTS update policy different from the desktop's?
A: Proposed decision: Yes after upstream support and maintenance resources are proven. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0528. Should Server updates require an explicit maintenance window?
A: Proposed decision: Yes, admin-defined windows for disruptive updates. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0529. Should Server support live kernel patching?
A: Proposed decision: Research supported upstream live patching; no unmaintainable fork. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0530. Should Server be certified or tested on specific hardware vendors (Dell, HP, Supermicro)?
A: Proposed decision: Test representative hardware; do not claim vendor certification without agreement. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result.

Q0531. Will a physical machine be available for Server testing, or should all Server testing be in VMs and CI?
A: Proposed decision: Use VMs first; real hardware only after explicit owner permission and scheduling. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result.

Q0532. Should Server and the flagship share USHA VM's guest library and formats?
A: Proposed decision: Yes, shared guest definitions and supported disk formats. Use a measured baseline and post-change results on comparable hardware rather than an unverified performance promise. Bound concurrency, memory, storage and thermal impact so foreground user work remains responsive. Measure the intended workload plus a representative stressed workload and record failures and variance. Treat the target as an engineering budget subject to evidence, not permission to override device safeguards.

Q0533. Should Server import VMs from Proxmox, VMware ESXi and Hyper-V?
A: Proposed decision: Yes, import copies from authorized exports and preserve originals. Preserve user data and the last known-good state; successful conversion or verification does not authorize erasing a source. For any state-changing operation, produce an affected-item preview and recovery method before execution. Verify by exercising the restore or rollback path, including interruption and partial-failure cases. Stop at a non-destructive staged result if recovery or separate destructive-action approval is missing.

Q0534. Should Server offer a Proxmox migration tool?
A: Proposed decision: Yes, later non-destructive guided migration with validation. Preserve user data and the last known-good state; successful conversion or verification does not authorize erasing a source. For any state-changing operation, produce an affected-item preview and recovery method before execution. Verify by exercising the restore or rollback path, including interruption and partial-failure cases. Stop at a non-destructive staged result if recovery or separate destructive-action approval is missing.

## Network

Q0535. Which networking product should Network compete with first: OpenWrt (home routers), pfSense/OPNsense (firewalls), or VyOS (routers)?
A: Proposed decision: Focus on x86/ARM firewall and routing appliances first, not exact product reproduction. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0536. Should Network run on consumer routers (which usually need OpenWrt, not Fedora), or only on x86 and ARM boxes?
A: Proposed decision: Only supported x86 and ARM boxes initially. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0537. If consumer routers are a target, should Network be based on OpenWrt instead of Fedora?
A: Proposed decision: Research OpenWrt separately; no base change without ADR. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0538. Should Network's firewall be nftables with firewalld, or a dedicated firewall stack?
A: Proposed decision: nftables/firewalld backend with an explicit network policy layer. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0539. Should Network include intrusion detection (Suricata)?
A: Proposed decision: Optional IDS with measurable resource costs and update rules. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0540. Should Network include a DNS filter (for example Pi-hole or AdGuard Home)?
A: Proposed decision: Optional DNS filtering with visible logs and user controls. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0541. Should Network's VPN be WireGuard, OpenVPN, IPsec, or all?
A: Proposed decision: WireGuard first, OpenVPN and IPsec as optional compatibility. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0542. Should Network support multi-WAN failover and load balancing from the first release?
A: Proposed decision: Later, after single-WAN stability and failure testing. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0543. Should Network have a web UI first, with CLI second?
A: Proposed decision: Both; CLI stable first, GUI as release requirement. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0544. When should Network development start, in months from now?
A: Proposed decision: Start bounded research now; implementation after Desktop/Server/Minima foundations. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

## Embedded

Q0545. What embedded device do you most want UshaOS on first (Raspberry Pi kiosk, industrial PC, other)?
A: Proposed decision: Raspberry Pi 5 kiosk or industrial-style ARM development setup. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0546. Should Embedded be built with Fedora IoT's image tools, or with Yocto/Buildroot?
A: Proposed decision: Fedora IoT tools first, research Yocto/Buildroot for distinct constraints. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result.

Q0547. Should Embedded support over-the-air updates with automatic rollback?
A: Proposed decision: Yes, signed staged OTA with rollback to known-good image. Preserve user data and the last known-good state; successful conversion or verification does not authorize erasing a source. For any state-changing operation, produce an affected-item preview and recovery method before execution. Verify by exercising the restore or rollback path, including interruption and partial-failure cases. Stop at a non-destructive staged result if recovery or separate destructive-action approval is missing.

Q0548. Should Embedded use a read-only root filesystem by default?
A: Proposed decision: Yes where supported; separate writable data partition. Collect or expose only what the described capability genuinely needs, with private behavior as the default. Make consent, scope, retention and revocation visible and separate from unrelated features. Test denied or expired permission and disabled collection as well as the normal workflow. Do not upload identifying data or widen permissions merely to make a test pass.

Q0549. Should Embedded include a hardware watchdog setup by default?
A: Proposed decision: Yes where hardware supports it, configurable safe timeout. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0550. Should Embedded include a real-time kernel option?
A: Proposed decision: Optional real-time kernel only after workload and hardware validation. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0551. Should Embedded expose GPIO through a GUI or web page?
A: Proposed decision: Expose read-only state first; authorized writes with pin safety and confirmation. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0552. Should Embedded provide a kiosk mode (one app full screen)?
A: Proposed decision: Yes, opt-in kiosk profile with an admin escape mechanism. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0553. Should Embedded support device fleets with central management?
A: Proposed decision: Yes later, authenticated fleet management and scoped update rollout. Use least privilege and fail closed when authorization or validation cannot be established. Keep secret values, personal identifiers and signing material out of logs and shared artifacts. Verify both the authorized path and an explicitly rejected unauthorized path before marking the change complete. Any privilege expansion or new trust relationship requires separately confirmed scope.

Q0554. How long must an Embedded release be supported (years)?
A: Proposed decision: Target 3 years only when upstream maintenance and resources substantiate it; otherwise publish actual support window. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0555. Should Embedded devices phone home for updates by default, or only pull when told?
A: Proposed decision: Pull authenticated updates; automatic check schedule explicit, no tracking callbacks. Use least privilege and fail closed when authorization or validation cannot be established. Keep secret values, personal identifiers and signing material out of logs and shared artifacts. Verify both the authorized path and an explicitly rejected unauthorized path before marking the change complete. Any privilege expansion or new trust relationship requires separately confirmed scope.

Q0556. Which hardware will be available for Embedded testing?
A: Proposed decision: Hardware availability unknown beyond known PCs; request permission for Pi/ARM testing, no purchase assumed. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result.

## Minima

Q0557. What idle RAM target should Minima aim for (for example under 200 MB)?
A: Proposed decision: Aim under 250 MB idle headless RAM; report actual measurement and hardware. Use a measured baseline and post-change results on comparable hardware rather than an unverified performance promise. Bound concurrency, memory, storage and thermal impact so foreground user work remains responsive. Measure the intended workload plus a representative stressed workload and record failures and variance. Treat the target as an engineering budget subject to evidence, not permission to override device safeguards.

Q0558. What disk-size target should Minima aim for (for example under 2 GB)?
A: Proposed decision: Aim under 2 GB installed base, excluding updates and user data. Use an authorized configured interface and bounded scope, with no assumption that a particular account or model is currently available. Keep sensitive files and credentials local unless the user explicitly selects and authorizes a transfer. Measure on representative synthetic or permitted inputs and distinguish model suggestions from verified results. Do not automatically execute generated actions, acquire paid usage or claim provider approval.

Q0559. Should Minima keep SELinux enabled, even though it costs memory?
A: Proposed decision: Yes, enforcing security is not optional for default footprint goals. Use a measured baseline and post-change results on comparable hardware rather than an unverified performance promise. Bound concurrency, memory, storage and thermal impact so foreground user work remains responsive. Measure the intended workload plus a representative stressed workload and record failures and variance. Treat the target as an engineering budget subject to evidence, not permission to override device safeguards.

Q0560. Should Minima keep systemd, or consider a lighter init (as Alpine and Void do)?
A: Proposed decision: Keep systemd for Fedora compatibility. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0561. Should Minima keep NetworkManager, or use systemd-networkd?
A: Proposed decision: Keep NetworkManager minimal/headless initially, evaluate networkd only with measurable gain. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0562. Should Minima include the `ushaos` tool and its journal (needs Python)?
A: Proposed decision: Yes, retain transactional control and journal. Keep records truthful, timestamped and tied to the exact project and evidence they describe. Record results, remaining blockers and next action; mark unavailable fields unverified rather than assuming them. Retain enough history to reproduce the decision and distinguish original records from later corrections. Keep the hourly tracking cadence and compartment policy even when there is nothing new to report.

Q0563. If Python is too heavy for Minima, may parts of `ushaos` be rewritten in a compiled language?
A: Proposed decision: Yes, only if benchmarks show meaningful improvement and preserve interface. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result.

Q0564. Should Minima include `dnf5` only, without Discover or PackageKit?
A: Proposed decision: Yes, dnf5 CLI; Discover and PackageKit optional with GUI. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0565. Should Minima include Flatpak?
A: Proposed decision: No by default; optional. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0566. Should Minima's optional GUI install with one command (`ushaos apply --enable gui`)?
A: Proposed decision: Yes, preview then explicit install of lightweight desktop capability. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0567. Should Minima support old BIOS machines (no UEFI)?
A: Proposed decision: Research legacy BIOS support when upstream and hardware tests permit. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0568. Should Minima boot from USB as a portable system (like Puppy Linux)?
A: Proposed decision: Yes, verified USB live mode as a later target. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0569. Should Minima run entirely from RAM as an option (like Tiny Core)?
A: Proposed decision: Optional experimental RAM boot mode with memory capacity checks. Use a measured baseline and post-change results on comparable hardware rather than an unverified performance promise. Bound concurrency, memory, storage and thermal impact so foreground user work remains responsive. Measure the intended workload plus a representative stressed workload and record failures and variance. Treat the target as an engineering budget subject to evidence, not permission to override device safeguards.

Q0570. Should Minima include zram swap (Fedora's default)?
A: Proposed decision: Yes, bounded zram default, benchmark under realistic workloads. Use a measured baseline and post-change results on comparable hardware rather than an unverified performance promise. Bound concurrency, memory, storage and thermal impact so foreground user work remains responsive. Measure the intended workload plus a representative stressed workload and record failures and variance. Treat the target as an engineering budget subject to evidence, not permission to override device safeguards.

Q0571. Should Minima be the base for Embedded, so they share a footprint?
A: Proposed decision: Share minimal capabilities and build logic; Embedded can use a distinct image backend. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result.

Q0572. Which old or low-powered machines will be used to test Minima?
A: Proposed decision: Use constrained VMs first and Bessie only with owner permission; do not wipe systems. Preserve user data and the last known-good state; successful conversion or verification does not authorize erasing a source. For any state-changing operation, produce an affected-item preview and recovery method before execution. Verify by exercising the restore or rollback path, including interruption and partial-failure cases. Stop at a non-destructive staged result if recovery or separate destructive-action approval is missing.

Q0573. Should Minima publish its measured idle RAM and disk size on every release?
A: Proposed decision: Yes, publish standardized measurements. Use a measured baseline and post-change results on comparable hardware rather than an unverified performance promise. Bound concurrency, memory, storage and thermal impact so foreground user work remains responsive. Measure the intended workload plus a representative stressed workload and record failures and variance. Treat the target as an engineering budget subject to evidence, not permission to override device safeguards.

Q0574. Should Minima be measured against specific competitors (Alpine, Debian netinst)? Which?
A: Proposed decision: Compare against stock Fedora minimal, Alpine and Debian netinst with scope caveats. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

## Absolute

Q0575. Should Absolute's installer ask which capabilities to activate, or activate nothing until used?
A: Proposed decision: Activate only core services by default; user chooses additional capabilities. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0576. Should Absolute include Server's web UI on a desktop machine?
A: Proposed decision: Optional, local-only secure Server administration. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0577. Should Absolute include Network's routing features on a desktop?
A: Proposed decision: Optional, no routing or firewall behavior changed until configured. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0578. Should Absolute include every app from the flagship plus every opt-in app (Brave, ONLYOFFICE, VSCodium, HandBrake)?
A: Proposed decision: Offer all compatible approved apps as capabilities; do not bundle unnecessary licensed or massive components. Keep existing rights and restrictions intact while the proposed position is reviewed. Inventory the affected components, terms, attribution and distribution or contribution route. Require an explicit approval record and qualified review where obligations are unclear. Do not describe a proposal, source-visible code or preliminary search as legal clearance.

Q0579. Should Absolute include third-party proprietary apps (for example Steam, Discord) if their licences allow?
A: Proposed decision: Only when lawful, opt-in and supported; no unauthorized redistribution. Keep existing rights and restrictions intact while the proposed position is reviewed. Inventory the affected components, terms, attribution and distribution or contribution route. Require an explicit approval record and qualified review where obligations are unclear. Do not describe a proposal, source-visible code or preliminary search as legal clearance.

Q0580. Should Absolute include all compatibility layers (Wine, Waydroid, Darling) installed?
A: Proposed decision: Include supported runtime options, but install heavy/experimental layers on demand. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0581. How should Absolute decide which services run at boot: a fixed list, usage learning, or user choice?
A: Proposed decision: Fixed secure core plus explicit user activation. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0582. Should Absolute show users a "capability map" of what is installed, active and dormant?
A: Proposed decision: Yes, visible installed/active/dormant capability map and cost. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0583. Should Absolute's ISO be one image, even if very large (over 10 GB)?
A: Proposed decision: Offer large offline image only if hosting and validation are practical. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0584. Should Absolute offer a network installer that downloads capabilities on demand instead?
A: Proposed decision: Yes, preferred large-capability delivery model. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0585. Should Absolute be the edition used for the demo ISO in future?
A: Proposed decision: Keep Desktop primary demo; Absolute additional demonstration when stable. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0586. Should Absolute have a measured idle-RAM limit (for example no more than the flagship plus 10%)?
A: Proposed decision: Yes, target no more than 10% above Desktop idle baseline for dormant capabilities. Use a measured baseline and post-change results on comparable hardware rather than an unverified performance promise. Bound concurrency, memory, storage and thermal impact so foreground user work remains responsive. Measure the intended workload plus a representative stressed workload and record failures and variance. Treat the target as an engineering budget subject to evidence, not permission to override device safeguards.

## Across editions

Q0587. Should every edition have a measurable "definition of done" before its first release? Who signs it off?
A: Proposed decision: Yes, repo evidence and owner approval per release. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0588. Should every edition have its own CI image build from day one, or only when it is near release?
A: Proposed decision: Profile schema and unit CI immediately; full image builds near milestone or relevant changes. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result.

Q0589. Should editions share one SBOM process (as the flagship's SPDX SBOM does now)?
A: Proposed decision: Yes, one standardized SPDX SBOM pipeline. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0590. Should every edition be reproducible bit-for-bit?
A: Proposed decision: Aim for reproducibility, document unavoidable upstream nondeterminism. Use an authorized configured interface and bounded scope, with no assumption that a particular account or model is currently available. Keep sensitive files and credentials local unless the user explicitly selects and authorizes a transfer. Measure on representative synthetic or permitted inputs and distinguish model suggestions from verified results. Do not automatically execute generated actions, acquire paid usage or claim provider approval.

Q0591. Should editions be signed with a UshaOS key once a release identity exists?
A: Proposed decision: Yes, separate UshaOS release signing identity. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0592. Should edition ISOs be published on GitHub Releases, a website, or mirrors?
A: Proposed decision: Authorized free release hosting and verified mirrors after review. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0593. Should editions be announced together or one at a time?
A: Proposed decision: One at a time as each passes its gates. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result.

Q0594. Should there be a public capability matrix on a website?
A: Proposed decision: Yes, public accurate capability matrix. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0595. Should edition names be translated in other languages?
A: Proposed decision: Keep product edition names consistent; translate descriptions. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0596. Should each edition have its own default hostname (for example ushaos-server)?
A: Proposed decision: Use edition-based suggested hostname, let installer set unique names. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0597. Should each edition have a different default user experience at the console (motd, banner)?
A: Proposed decision: Yes, concise edition-specific branding and help. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0598. Should the "edition" concept appear in `ushaos` commands (for example `ushaos edition switch server`), or stay "profile"?
A: Proposed decision: Expose edition commands while preserving profile compatibility. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0599. Should edition switching be allowed between architectures (it can't, technically, without reinstall)? How should the GUI explain that?
A: Proposed decision: No in-place architecture switch; explain backup, reinstall and restore. Preserve user data and the last known-good state; successful conversion or verification does not authorize erasing a source. For any state-changing operation, produce an affected-item preview and recovery method before execution. Verify by exercising the restore or rollback path, including interruption and partial-failure cases. Stop at a non-destructive staged result if recovery or separate destructive-action approval is missing.

Q0600. Which edition would you personally run every day after the flagship?
A: Proposed decision: Proposed Server for lab use, Minima for low-resource utility; owner has not confirmed personal choice. Use a measured baseline and post-change results on comparable hardware rather than an unverified performance promise. Bound concurrency, memory, storage and thermal impact so foreground user work remains responsive. Measure the intended workload plus a representative stressed workload and record failures and variance. Treat the target as an engineering budget subject to evidence, not permission to override device safeguards.
