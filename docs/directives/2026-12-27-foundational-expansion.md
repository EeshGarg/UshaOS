# Owner directive, 2026-12-27: Usha OS Foundational Expansion Mandate

Recorded verbatim as the owner gave it. How UshaOS acts on it, and in what
order, is in ADR 0013. Open questions for the owner are in `questions/`.

---

# USHA OS — FOUNDATIONAL EXPANSION MANDATE

## 1. The Usha philosophy

Usha OS is not intended to become another conventional Linux distribution with a different wallpaper, package selection and desktop configuration.

We are building a comprehensive operating system ecosystem that maximizes existing open-source engineering, removes artificial capability restrictions and makes sophisticated computing accessible.

Our foundational principles are:

- The sky was never the limit.
- Perfection is a moving goalpost.
- The user owns the computer.
- Hardware determines capability, not artificial software restrictions.
- Compatibility is preferable to ecosystem exclusivity.
- Complexity belongs in the implementation, not the user experience.
- Reuse existing engineering before reinventing it.
- Minimize technical debt aggressively.
- The terminal is a choice, not a prerequisite.
- You will run your software in a GUI, and you will be happy.

The final statement is humorous in wording but serious in engineering intent.

Preserve the existing Usha OS rebase/debase architecture and all established foundational requirements. This mandate expands the existing project rather than replacing or restarting it.

## 2. Establish the Usha OS family

Develop six editions sharing one authoritative core, common infrastructure, reusable components and compatible system management interfaces.

Do not create six independently maintained distributions or unnecessarily separate repositories.

### 2.1 Usha OS Minima

The smallest practical implementation of Usha OS.

The objective is to reach the practical floor of resource consumption without removing critical functionality, security or system integrity.

Requirements:

- Extremely low RAM consumption.
- Extremely low storage consumption.
- Minimal CPU requirements.
- Support for older and low-powered hardware.
- No desktop environment by default.
- Minimal background services.
- Optional lightweight graphical environments.
- Full command-line administration.
- Preservation of essential Usha OS capabilities.
- Ability to install additional capabilities later.
- Aggressive measurement of idle and operational resource consumption.

Investigate Alpine Linux, Tiny Core Linux, antiX, Puppy Linux, Void Linux and other minimal distributions.

Do not sacrifice critical functionality merely to advertise an impressive resource consumption number.

### 2.2 Usha OS Embedded

An edition designed for embedded systems, industrial computing, dedicated appliances, kiosks and single-board computers.

Follow established industry practices rather than unnecessarily inventing new standards.

Investigate:

- ARM64, x86-64 and RISC-V.
- Cross-compilation.
- Hardware abstraction.
- GPIO and peripheral integration.
- Watchdog systems.
- Read-only filesystem configurations.
- Atomic updates and rollback.
- Automated provisioning.
- Real-time kernel options.
- Long-term support requirements.
- Optional minimal graphical interfaces or window managers.

Study Yocto, Buildroot, Raspberry Pi OS, Ubuntu Core, BalenaOS and other relevant embedded platforms.

### 2.3 Usha OS Server

A comprehensive server operating system capable of competing with established server distributions and infrastructure platforms.

Investigate and integrate:

- Virtualization.
- Container management.
- Graphical infrastructure administration.
- Storage management.
- Snapshots and rollback.
- Backup and restoration.
- Cluster management.
- High availability.
- Virtual machine migration.
- GPU passthrough.
- Remote administration.
- Infrastructure monitoring.
- Software-defined networking.
- Automated deployment.
- Resource allocation and scheduling.

Proxmox VE must receive particular competitive attention.

Also investigate TrueNAS SCALE, Debian, Ubuntu Server, Fedora Server, Rocky Linux, AlmaLinux, XCP-ng, Unraid and other relevant platforms.

Reuse compatible upstream components wherever possible.

Server administration must have a comprehensive graphical interface, preferably accessible remotely through a secure browser interface without requiring a local desktop environment.

### 2.4 Usha OS

The titular flagship operating system for laptops, desktops and personal workstations.

This edition represents the complete mainstream Usha OS experience.

Prioritize:

- Desktop usability.
- KDE Plasma integration.
- Usha Continuity.
- Native .lexe support.
- Usha VM.
- Application compatibility.
- Gaming.
- Productivity.
- Hardware compatibility.
- Power efficiency.
- Privacy.
- Security.
- Accessibility.
- System recovery.
- Windows migration.
- Comprehensive graphical administration.

The flagship should compete not only with Linux distributions but also with Windows and macOS in practical usability.

### 2.5 Usha OS Network

A specialized edition for networking infrastructure.

This is a longer-term initiative. Document and architect it now, but do not unnecessarily divert compute from higher-priority foundational development.

Investigate:

- Routing and switching.
- Firewall management.
- VLANs.
- VPN infrastructure.
- DNS and DHCP.
- Intrusion detection.
- Network monitoring.
- Traffic shaping.
- Multi-WAN configurations.
- Network segmentation.
- High availability.
- Software-defined networking.
- Secure graphical administration.

Study OpenWrt, pfSense, OPNsense, VyOS, IPFire, RouterOS and other networking platforms.

### 2.6 Usha OS Absolute

The unrestricted, comprehensive edition of Usha OS.

Absolute must provide the complete supported capability portfolio of the Usha OS ecosystem from the initial installation.

This includes the capabilities developed for Minima, Embedded, Server, the flagship desktop and eventually Network.

The user's hardware and practical technical constraints determine what can be executed, not artificial edition restrictions.

Everything available does not mean everything running.

Implement intelligent service activation, resource management, modular execution and on-demand functionality.

Absolute must not become a bloated operating system simply because it contains a comprehensive capability portfolio.

Do not artificially restrict other editions from acquiring capabilities available in Absolute where technically compatible.

The name Absolute is the current preferred designation. Modern Perfection, or MP, is reserved as a potential mid-generation refinement and optimization initiative rather than a permanent operating system edition.

## 3. Shared architecture and edition management

All editions must share a common authoritative foundation.

Develop capabilities as modular, reusable components rather than permanently attaching them to individual editions.

Investigate edition manifests, dependency graphs, capability profiles and reversible installation mechanisms.

Preserve and extend the existing rebase/debase architecture.

Where technically practical, users should be able to transition between editions or acquire capabilities from another edition without reinstalling the entire operating system.

Account for incompatible hardware architectures, storage requirements, security profiles and other legitimate technical limitations.

Maintain:

- One authoritative source of truth.
- Shared testing infrastructure.
- Shared documentation.
- Shared security updates.
- Shared package management.
- Shared system management APIs.
- Shared release engineering.
- Reproducible edition builds.

Avoid permanent fragmentation.

## 4. Mandatory GUI-first engineering doctrine

The terminal must be a choice, not a prerequisite.

Every major user-facing system capability must have a graphical management interface wherever technically practical.

This includes:

- Package management.
- Application installation.
- System updates.
- Rebase and debase.
- Edition transitions.
- Kernel management.
- Driver installation.
- Hardware management.
- Virtualization.
- Containers.
- Networking.
- Firewall configuration.
- Storage and partitioning.
- Filesystem management.
- Backup and restoration.
- Scheduled tasks.
- System services.
- Power management.
- Performance monitoring.
- AI provider configuration.
- Application compatibility layers.
- Security configuration.
- Troubleshooting.
- System recovery.
- Cross-device continuity.

Do not create independent implementations of the same functionality for the GUI and CLI.

Use a shared backend architecture:

1. Graphical interface.
2. Command-line interface.
3. Programmatic API.
4. Shared authoritative system management implementation.

All interfaces should invoke the same validated underlying operations.

Prefer existing KDE, Qt, GNU, systemd, freedesktop and other established upstream technologies where appropriate.

Graphical interfaces should expose advanced functionality rather than hiding it unnecessarily.

Where practical, display the equivalent terminal command for graphical operations. Allow users to inspect, understand and reproduce system changes.

Destructive or security-sensitive operations must retain appropriate authorization, confirmation and recovery mechanisms.

Minima remains intentionally headless by default. Embedded may remain headless or use a minimal graphical environment. Server and Network may expose browser-based administration.

## 5. Usha Continuity

Develop a comprehensive cross-device continuity ecosystem inspired by Apple Continuity, without requiring users to purchase devices from a single manufacturer.

Use KDE Connect as a foundational technology rather than unnecessarily reinventing device communication protocols.

Investigate, integrate and improve:

- Universal clipboard.
- Nearby file sharing.
- Notification synchronization.
- SMS and messaging integration.
- Phone call integration where permitted.
- Application handoff.
- Shared browser sessions.
- Cross-device document continuation.
- Phone filesystem access.
- Wireless webcam functionality.
- Secondary displays.
- Android screen mirroring.
- Remote device control.
- Shared keyboards and mice.
- Shared peripherals.
- Folder synchronization.
- Battery monitoring.
- Automatic hotspot integration where supported.
- Device discovery.
- Unified device management.
- Media synchronization.
- Secure remote connectivity.
- Workspace and application-state synchronization.

Investigate the following upstream projects:

https://invent.kde.org/network/kdeconnect-kde

https://invent.kde.org/network/kdeconnect-android

https://invent.kde.org/network/kdeconnect-ios

https://github.com/GSConnect/gnome-shell-extension-gsconnect

https://github.com/localsend/localsend

https://github.com/syncthing/syncthing

https://github.com/Genymobile/scrcpy

https://github.com/pavlobu/deskreen

https://github.com/any1/wayvnc

https://gitlab.freedesktop.org/pipewire/pipewire

https://github.com/input-leap/input-leap

https://github.com/waydroid/waydroid

These are research candidates, not mandatory dependencies. Verify maintenance status, licensing, security, compatibility and actual capabilities before adoption.

Prioritize Android and Linux interoperability initially while investigating Windows, macOS and iOS support.

Document platform restrictions honestly. Do not promise functionality that mobile operating systems prevent third-party applications from implementing.

Usha Continuity must be local-first, encrypted, permission-based and independent of mandatory cloud accounts or subscriptions.

## 6. Universal application compatibility

Usha OS must aggressively pursue application compatibility across existing software ecosystems.

Investigate:

- Native Linux applications.
- Windows applications.
- macOS applications.
- Android applications.
- Web applications.
- Native .lexe applications.
- Virtualized operating systems.
- Containerized applications.
- Legacy software.

Relevant initial research:

https://github.com/wine-mirror/wine

https://github.com/ValveSoftware/Proton

https://github.com/darlinghq/darling

https://github.com/waydroid/waydroid

https://github.com/bottlesdevs/Bottles

https://github.com/lutris/lutris

https://github.com/flatpak/flatpak

https://github.com/containers/podman

https://gitlab.com/qemu-project/qemu

Conduct dedicated research into emerging macOS application compatibility projects, including newer AI-assisted compatibility-layer development initiatives.

Do not assume Darling represents the current ceiling of macOS compatibility on Linux.

Identify actual working implementations, source repositories, supported APIs, graphical application compatibility, architecture support and licensing constraints.

Distinguish between native compatibility layers, translation layers, emulation and virtualization.

Develop a unified graphical application compatibility manager that allows users to install, configure, launch, troubleshoot and remove applications without requiring terminal interaction.

Never misrepresent experimental compatibility as production-ready support.

## 7. Top 100 Linux distributions competitive engineering audit

Conduct a comprehensive audit of 100 significant Linux distributions.

Use multiple discovery sources, including:

https://distrowatch.com

https://github.com

https://gitlab.com

Official distribution websites, documentation, package repositories and source repositories.

DistroWatch page-hit rankings must not be misrepresented as installed market share.

Include mainstream, minimal, embedded, server, networking, gaming, security, privacy, educational, declarative, atomic and specialized distributions.

For every distribution, document:

1. Distribution name.
2. Primary purpose.
3. Target audience.
4. Architectural foundation.
5. Defining features.
6. Killer features.
7. Competitive advantages.
8. Technical weaknesses.
9. Exact upstream source repositories.
10. Relevant source files or components.
11. Licensing requirements.
12. Fedora compatibility.
13. Integration dependencies.
14. Resource requirements.
15. Maintenance burden.
16. Relevant Usha OS editions.
17. Proposed integration strategy.
18. Proposed improvements.
19. Measurable criteria for exceeding the existing implementation.
20. Testing and regression requirements.

For each killer feature, determine whether Usha OS should:

- Integrate the existing implementation.
- Package the existing implementation.
- Adapt existing code.
- Extend an existing upstream project.
- Contribute improvements upstream.
- Independently implement missing functionality.
- Reject the feature where it provides insufficient value.

Do not merely produce a list of competitors.

Produce a competitive engineering roadmap backed by source code, technical evidence and measurable objectives.

## 8. Open-source acquisition and reuse

Aggressively leverage existing open-source engineering.

We do not need to rewrite functioning technologies merely to claim ownership over their implementation.

Where legally permitted, acquire, integrate, adapt and improve relevant upstream code.

Prefer:

1. Existing maintained packages.
2. Configuration and integration.
3. Plugins and extensions.
4. Upstream contributions.
5. Minimal downstream patches.
6. Forks only when justified.
7. Independent implementations only when necessary.

Maintain complete licensing compliance, attribution, copyright notices and source distribution obligations.

Do not incorporate proprietary code without authorization.

Maintain a software bill of materials, dependency inventory and upstream tracking mechanism.

Avoid creating 100 permanent downstream forks simply because we audited 100 distributions.

## 9. Competitive standards

The objective is not to claim that Usha OS is superior through marketing language.

Demonstrate improvements through measurable engineering outcomes.

Establish benchmarks for:

- Idle RAM consumption.
- Storage consumption.
- Boot performance.
- Application launch performance.
- Battery life.
- CPU and GPU utilization.
- Application compatibility.
- Hardware compatibility.
- Recovery reliability.
- Update reliability.
- Graphical administration coverage.
- Accessibility.
- Security.
- Network throughput.
- Virtualization performance.
- User workflow completion.
- Maintenance complexity.

Maintain a competitive capability matrix for every Usha OS edition.

Distinguish implemented, tested, experimental, planned and unsupported functionality.

Never fabricate benchmark results or completion percentages.

## 10. Performance and resource management

Support multithreading wherever it provides measurable benefits.

Optimize both the development infrastructure and the resulting operating system.

Investigate:

- Lazy service activation.
- Parallel initialization.
- Memory-efficient background services.
- Resource-aware scheduling.
- Hardware acceleration.
- Efficient caching.
- CPU topology awareness.
- NUMA awareness.
- Power management.
- Automatic capability detection.
- Graceful degradation on older hardware.

Minima should pursue the practical lower bound of resource consumption.

Absolute should pursue the expanding upper bound of supported functionality without unnecessarily consuming resources.

The sky was never the limit.

## 11. Development operations

Continue operating within the established Usha Corporation of America development framework.

Coordinate with MrManager and MrsKnowledge.

Maintain dedicated historical documentation, architecture decisions, development records and cross-project knowledge synchronization.

Preserve established DevOps.md and Claude.md requirements.

Use headless development where practical and officially supported.

Continue useful development while tests execute.

Offload suitable testing workloads to available secondary machines when authorized and beneficial.

Respect current compute allocations, memory limits and portfolio priorities. Do not interpret this mandate as permission to reactivate dormant projects or consume unlimited resources.

Publish working prototypes and demonstrations frequently.

Maintain the established demonstration directory:

/projects/demos/Usha OS/

Include extended demonstrations where appropriate.

Maintain hourly reports while Usha OS is actively assigned development resources.

Report actual achievements, test results, blockers, architectural decisions and next actions.

## 12. Initial execution priorities

Do not attempt to implement every initiative simultaneously.

Begin by:

1. Auditing the existing Usha OS architecture.
2. Establishing the six-edition architecture and capability model.
3. Preserving and validating rebase/debase functionality.
4. Creating the top-100 distribution research framework.
5. Beginning the competitive source-code audit.
6. Designing the shared GUI, CLI and API management architecture.
7. Investigating KDE Connect and Usha Continuity integration.
8. Investigating emerging macOS compatibility technologies.
9. Establishing measurable resource and compatibility baselines.
10. Producing working prototypes for the highest-value foundational improvements.

Maintain a long-term roadmap with explicit dependencies and priorities.

Ask questions when decisions materially affect architecture, security, licensing, cost or product direction.

Record unresolved questions in a persistent knowledge system. Do not repeatedly ask questions that have already been answered.

## 13. Final directive

Usha OS is an operating system family, a compatibility ecosystem and a long-term engineering initiative.

Minima finds the practical floor.

Absolute refuses to impose an artificial ceiling.

The flagship makes sophisticated computing accessible.

Server, Embedded and Network extend the same foundation into specialized environments.

Modern Perfection represents the continuous refinement of what already exists.

We are not pursuing feature accumulation for its own sake. We are pursuing capability, compatibility, reliability, accessibility and efficiency.

Perfection is a moving goalpost.

The terminal is a choice.

The sky was never the limit.

Investigate. Architect. Integrate. Improve. Test. Document. Demonstrate. Iterate.
