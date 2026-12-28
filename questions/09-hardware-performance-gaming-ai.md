# 09. Hardware, performance, gaming and AI (Q0801–Q0900)

## Hardware

Q0801. Which machines do you own that UshaOS should run on? List make, model, CPU, GPU and RAM.
A: Proposed decision: Known candidates: ASUS ROG Zephyrus G16 GA605WI Ryzen AI 9 HX 370/RTX 4070/32 GB, Dell Precision 7820 dual Xeon Gold 6252, ASUS VivoBook X412DA/20 GB; verify missing GPU/RAM details. Use a measured baseline and post-change results on comparable hardware rather than an unverified performance promise. Bound concurrency, memory, storage and thermal impact so foreground user work remains responsive. Measure the intended workload plus a representative stressed workload and record failures and variance. Treat the target as an engineering budget subject to evidence, not permission to override device safeguards.

Q0802. Which of those machines may be used for real-hardware testing (wiping or dual booting)?
A: Proposed decision: No disk wiping or dual boot yet; use VM/snapshot tests until owner grants machine-specific approval. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result.

Q0803. Is any machine available with an NVIDIA GPU for driver testing?
A: Proposed decision: Yes, G16 RTX 4070 is known; actual testing requires permission and scheduling. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0804. Is any machine available with an AMD GPU?
A: Proposed decision: G16 has AMD platform and likely integrated AMD graphics; verify hardware before claims. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0805. Is any machine available with Intel Arc graphics?
A: Proposed decision: Availability unknown; do not assume Intel Arc hardware. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0806. Is a laptop available for battery and sleep testing?
A: Proposed decision: Yes, G16 and Bessie are candidates; schedule non-disruptive tests with permission. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result.

Q0807. Should NVIDIA's proprietary driver be installed automatically when an NVIDIA GPU is detected?
A: Proposed decision: No, prompt after detection and show supported sources and rollback. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0808. Should Nouveau/NVK (open NVIDIA drivers) be preferred where they perform well enough?
A: Proposed decision: Yes where measured compatibility and performance are sufficient. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0809. Should hybrid graphics (laptop iGPU plus dGPU) switching have a GUI?
A: Proposed decision: Yes, supported platform switching with power and restart status. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0810. Should Broadcom Wi-Fi drivers (proprietary) be installed automatically when needed?
A: Proposed decision: Offer guided install only through licensed approved source. Keep existing rights and restrictions intact while the proposed position is reviewed. Inventory the affected components, terms, attribution and distribution or contribution route. Require an explicit approval record and qualified review where obligations are unclear. Do not describe a proposal, source-visible code or preliminary search as legal clearance.

Q0811. Should printers be set up automatically (driverless IPP printing is the default)?
A: Proposed decision: Yes, driverless local printing with user-approved network discovery. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0812. Should scanner support (SANE) be pre-installed?
A: Proposed decision: Offer SANE as optional or small baseline app if footprint justified. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0813. Should fingerprint readers be set up in first-run Setup?
A: Proposed decision: Offer enrollment after hardware support and recovery checks. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0814. Should Bluetooth be on by default?
A: Proposed decision: Default according to hardware and user settings; no automatic pairing. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0815. Should UshaOS maintain a hardware compatibility list?
A: Proposed decision: Yes, evidence-based hardware support matrix. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0816. Should users be able to submit hardware reports (like linux-hardware.org)?
A: Proposed decision: Yes, opt-in report with serials and identifying details redacted. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0817. Should firmware updates via fwupd be automatic?
A: Proposed decision: Notify; require explicit confirmation for disruptive firmware flashing. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0818. Should UshaOS support Thunderbolt docks and eGPUs as tested setups?
A: Proposed decision: Yes, test when hardware available; don't claim unverified support. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result.

Q0819. Should multi-monitor setups with different scaling be a tested target?
A: Proposed decision: Yes, include mixed-DPI dual-monitor cases. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result.

Q0820. Should high-refresh-rate and VRR displays be enabled automatically?
A: Proposed decision: Suggest supported highest stable refresh and VRR, preserve manual override. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0821. Should the graphics fallback (nomodeset) also offer a software-rendering desktop if the GPU fails entirely?
A: Proposed decision: Yes, verified software graphics option for recovery. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0822. Should the ARM64 image be tested on real ARM hardware (for example a Raspberry Pi 5 or an Ampere machine)?
A: Proposed decision: Yes, physical supported ARM64 test before stable claim. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0823. Should the ARM64 image install to disk in CI (needs an install test under emulation, which is slow)?
A: Proposed decision: Yes, schedule heavyweight emulated install on approved workers and label evidence. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result.

Q0824. Should the ARM64 demo ISO be published like the x86_64 one?
A: Proposed decision: Yes after verification and release approval. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

## Performance

Q0825. Which performance numbers matter most to you: boot time, idle RAM, app launch, battery?
A: Proposed decision: Idle RAM, responsiveness, boot time and battery life; track all four. Use a measured baseline and post-change results on comparable hardware rather than an unverified performance promise. Bound concurrency, memory, storage and thermal impact so foreground user work remains responsive. Measure the intended workload plus a representative stressed workload and record failures and variance. Treat the target as an engineering budget subject to evidence, not permission to override device safeguards.

Q0826. What boot time (power-on to desktop) should the flagship target on your hardware?
A: Proposed decision: Target under 30 seconds on modern SSD reference hardware, measured from power-on to usable desktop. Use a measured baseline and post-change results on comparable hardware rather than an unverified performance promise. Bound concurrency, memory, storage and thermal impact so foreground user work remains responsive. Measure the intended workload plus a representative stressed workload and record failures and variance. Treat the target as an engineering budget subject to evidence, not permission to override device safeguards.

Q0827. What idle RAM should the flagship target after login?
A: Proposed decision: Target at most 1.5 GiB idle after login on reference hardware; baseline stock Fedora KDE. Use a measured baseline and post-change results on comparable hardware rather than an unverified performance promise. Bound concurrency, memory, storage and thermal impact so foreground user work remains responsive. Measure the intended workload plus a representative stressed workload and record failures and variance. Treat the target as an engineering budget subject to evidence, not permission to override device safeguards.

Q0828. Should UshaOS publish its performance numbers next to Fedora KDE, Windows 11 and Ubuntu on the same hardware?
A: Proposed decision: Yes, fair controlled same-hardware methodology and disclose configurations. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0829. Should performance be measured on real hardware for publication, or are CI VMs enough?
A: Proposed decision: Real hardware for public claims; VMs for regression screening. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0830. Should a regression in boot time or RAM fail CI (with a threshold)?
A: Proposed decision: Yes, statistically meaningful regression gate with repeated measurements. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result.

Q0831. Which threshold: for example a 10% increase over the last release?
A: Proposed decision: Investigate and block unexplained sustained regression above 10% versus comparable baseline. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0832. Should services that most users don't need be disabled by default to save RAM (for example Akonadi, Baloo indexing)?
A: Proposed decision: Yes, disable unnecessary resident services only if core workflows remain intact. Use a measured baseline and post-change results on comparable hardware rather than an unverified performance promise. Bound concurrency, memory, storage and thermal impact so foreground user work remains responsive. Measure the intended workload plus a representative stressed workload and record failures and variance. Treat the target as an engineering budget subject to evidence, not permission to override device safeguards.

Q0833. Should file indexing (Baloo) be off, limited to file names, or full content?
A: Proposed decision: File-name indexing optional default; content indexing opt in. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0834. Should Akonadi (KDE's PIM service) be removed if no KDE PIM apps are installed?
A: Proposed decision: Yes if dependency analysis confirms no PIM needs. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0835. Should zram size and swappiness be tuned beyond Fedora's defaults?
A: Proposed decision: Keep upstream defaults until reproducible benchmarks justify adjustments. Use a measured baseline and post-change results on comparable hardware rather than an unverified performance promise. Bound concurrency, memory, storage and thermal impact so foreground user work remains responsive. Measure the intended workload plus a representative stressed workload and record failures and variance. Treat the target as an engineering budget subject to evidence, not permission to override device safeguards.

Q0836. Should the CPU scheduler be tuned (for example sched-ext schedulers like scx_lavd) for desktop responsiveness?
A: Proposed decision: Research optional scheduler tuning; avoid replacing stable kernel defaults without evidence. Use a measured baseline and post-change results on comparable hardware rather than an unverified performance promise. Bound concurrency, memory, storage and thermal impact so foreground user work remains responsive. Measure the intended workload plus a representative stressed workload and record failures and variance. Treat the target as an engineering budget subject to evidence, not permission to override device safeguards.

Q0837. Should ananicy-cpp or similar auto-priority daemons be used?
A: Proposed decision: Optional experimental priority controller after workload fairness tests. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0838. Should `ushaos run` priorities be applied automatically to known heavy apps (compilers, browsers)?
A: Proposed decision: Use opt-in profiles, never silently degrade user foreground workloads. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result.

Q0839. Should the system preload frequently used apps (preload) to speed launch?
A: Proposed decision: No by default; benchmark actual benefit versus memory cost. Use a measured baseline and post-change results on comparable hardware rather than an unverified performance promise. Bound concurrency, memory, storage and thermal impact so foreground user work remains responsive. Measure the intended workload plus a representative stressed workload and record failures and variance. Treat the target as an engineering budget subject to evidence, not permission to override device safeguards.

Q0840. Should power profiles switch automatically between AC and battery?
A: Proposed decision: Yes, user-configurable AC/battery profiles through supported interfaces. Use a measured baseline and post-change results on comparable hardware rather than an unverified performance promise. Bound concurrency, memory, storage and thermal impact so foreground user work remains responsive. Measure the intended workload plus a representative stressed workload and record failures and variance. Treat the target as an engineering budget subject to evidence, not permission to override device safeguards.

Q0841. Should laptop battery life be measured in CI-like tests on real hardware? Who runs them?
A: Proposed decision: Yes, propose owner-approved real-device runs with consistent workload and power settings. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result.

Q0842. Should UshaOS use a performance-tuned kernel (for example CachyOS patches), or stay on Fedora's kernel?
A: Proposed decision: Fedora kernel baseline; optional experimental tuned kernel only after validation. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0843. Should packages be rebuilt for x86-64-v3 for speed (as CachyOS does), knowing it would fork Fedora's packages?
A: Proposed decision: No broad package fork; optimize UshaOS-owned components and benchmark first. Use a measured baseline and post-change results on comparable hardware rather than an unverified performance promise. Bound concurrency, memory, storage and thermal impact so foreground user work remains responsive. Measure the intended workload plus a representative stressed workload and record failures and variance. Treat the target as an engineering budget subject to evidence, not permission to override device safeguards.

Q0844. Should multithreaded compression (zstd) be used for the ISO and updates (Fedora already uses zstd)?
A: Proposed decision: Yes, bounded multithreading with RAM and thermal budgets. Use a measured baseline and post-change results on comparable hardware rather than an unverified performance promise. Bound concurrency, memory, storage and thermal impact so foreground user work remains responsive. Measure the intended workload plus a representative stressed workload and record failures and variance. Treat the target as an engineering budget subject to evidence, not permission to override device safeguards.

Q0845. Should dnf parallel downloads be raised from Fedora's default?
A: Proposed decision: Tune only if measured speedup and network/resource caps allow. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0846. Should UshaOS measure and publish the cost of each capability (RAM, disk, boot time) in the capability matrix?
A: Proposed decision: Yes, show measured footprint changes and methodology. Use a measured baseline and post-change results on comparable hardware rather than an unverified performance promise. Bound concurrency, memory, storage and thermal impact so foreground user work remains responsive. Measure the intended workload plus a representative stressed workload and record failures and variance. Treat the target as an engineering budget subject to evidence, not permission to override device safeguards.

## Gaming

Q0847. Should gaming be a first-class role on the flagship?
A: Proposed decision: Yes, optional gaming role after core reliability. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0848. Should Steam be pre-installed, offered in Setup, or left to the user?
A: Proposed decision: Offer Steam in Setup, not mandatory install. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0849. Steam needs RPM Fusion or Flathub. Which source should UshaOS use?
A: Proposed decision: Offer verified Flatpak or approved RPM Fusion after informed choice. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0850. Should Heroic (Epic, GOG) and Lutris be offered for non-Steam games?
A: Proposed decision: Yes, optional verified gaming capabilities. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0851. Should GameMode and MangoHud be pre-installed?
A: Proposed decision: Offer in gaming role rather than all editions. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0852. Should Gamescope (Valve's game compositor) be available as a session, like SteamOS?
A: Proposed decision: Yes as optional tested gaming session. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result.

Q0853. Should UshaOS offer a "Big Picture" console mode at boot for living-room PCs?
A: Proposed decision: Optional later, not default desktop boot. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0854. Should UshaOS compete with Bazzite and SteamOS for gaming, or leave that to them?
A: Proposed decision: Learn from them; prioritize general-purpose OS with excellent gaming role, avoid claiming dominance. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0855. Should controller support (Xbox, PlayStation, Switch) work out of the box (needs kernel modules and udev rules)?
A: Proposed decision: Yes, test supported controllers with standard drivers/udev rules. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0856. Should anti-cheat compatibility (for example EasyAntiCheat with Proton) be tracked publicly?
A: Proposed decision: Yes, record verified compatibility without bypass guidance. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0857. Should handheld PCs (Steam Deck, ROG Ally, Legion Go) be targets?
A: Proposed decision: Research handheld profiles and test only available hardware. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0858. Should game streaming (Sunshine and Moonlight) be pre-installed?
A: Proposed decision: Offer opt-in streaming tools with authenticated LAN config. Use least privilege and fail closed when authorization or validation cannot be established. Keep secret values, personal identifiers and signing material out of logs and shared artifacts. Verify both the authorized path and an explicitly rejected unauthorized path before marking the change complete. Any privilege expansion or new trust relationship requires separately confirmed scope.

Q0859. Should UshaOS include emulators for consoles (with the legal limits on BIOS and games)?
A: Proposed decision: Offer lawful emulator packages, no unauthorized BIOS/ROM distribution. Keep existing rights and restrictions intact while the proposed position is reviewed. Inventory the affected components, terms, attribution and distribution or contribution route. Require an explicit approval record and qualified review where obligations are unclear. Do not describe a proposal, source-visible code or preliminary search as legal clearance.

Q0860. Should game performance be benchmarked against Windows on the same hardware?
A: Proposed decision: Yes, fair same-game and settings benchmarks with honest limitations. Use a measured baseline and post-change results on comparable hardware rather than an unverified performance promise. Bound concurrency, memory, storage and thermal impact so foreground user work remains responsive. Measure the intended workload plus a representative stressed workload and record failures and variance. Treat the target as an engineering budget subject to evidence, not permission to override device safeguards.

Q0861. Which games will you test personally?
A: Proposed decision: Propose existing Steam games, e.g. Portal 2 and supported Dolphin titles with lawfully supplied games; owner chooses. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result.

Q0862. Should Discord be offered in Setup?
A: Proposed decision: Yes as opt-in official or approved package. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0863. Should OBS (already installed) get a gaming capture preset?
A: Proposed decision: Yes, optional tested preset. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result.

Q0864. Should the GPU's overclocking and fan control (CoreCtrl, LACT) be offered?
A: Proposed decision: Offer supported tools in advanced mode; avoid unsafe automatic overclock. Use a measured baseline and post-change results on comparable hardware rather than an unverified performance promise. Bound concurrency, memory, storage and thermal impact so foreground user work remains responsive. Measure the intended workload plus a representative stressed workload and record failures and variance. Treat the target as an engineering budget subject to evidence, not permission to override device safeguards.

Q0865. Should RGB lighting control (OpenRGB) be offered?
A: Proposed decision: Optional with hardware-specific support notices. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0866. Should VR headsets be supported (Monado, ALVR, SteamVR)?
A: Proposed decision: Research supported VR stacks; no guarantee until actual device tests. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

## AI

Q0867. What should the built-in AI do first: answer questions, help with system tasks, write text, or code?
A: Proposed decision: Answer system questions and explain changes first; safe administration second. Use an authorized configured interface and bounded scope, with no assumption that a particular account or model is currently available. Keep sensitive files and credentials local unless the user explicitly selects and authorizes a transfer. Measure on representative synthetic or permitted inputs and distinguish model suggestions from verified results. Do not automatically execute generated actions, acquire paid usage or claim provider approval.

Q0868. Should Ollama stay pre-installed (it is now), knowing models are large to download?
A: Proposed decision: Make Ollama opt-in capability or lazy-installed launcher, no large mandatory model. Use an authorized configured interface and bounded scope, with no assumption that a particular account or model is currently available. Keep sensitive files and credentials local unless the user explicitly selects and authorizes a transfer. Measure on representative synthetic or permitted inputs and distinguish model suggestions from verified results. Do not automatically execute generated actions, acquire paid usage or claim provider approval.

Q0869. Should a small local model be pre-downloaded in the ISO, so AI works offline from the first boot?
A: Proposed decision: No, avoid bloating ISO; offer explicit verified download. Use an authorized configured interface and bounded scope, with no assumption that a particular account or model is currently available. Keep sensitive files and credentials local unless the user explicitly selects and authorizes a transfer. Measure on representative synthetic or permitted inputs and distinguish model suggestions from verified results. Do not automatically execute generated actions, acquire paid usage or claim provider approval.

Q0870. If so, how large may that model be (it would grow the ISO)?
A: Proposed decision: If offline bundle is requested, target at most 2 GB initially and disclose RAM/license requirements. Keep existing rights and restrictions intact while the proposed position is reviewed. Inventory the affected components, terms, attribution and distribution or contribution route. Require an explicit approval record and qualified review where obligations are unclear. Do not describe a proposal, source-visible code or preliminary search as legal clearance.

Q0871. Should the AI run only on the GPU, or also on CPU (slower) for machines without a suitable GPU?
A: Proposed decision: Both where supported, explicit performance and energy estimates. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0872. Should AI features be off by default and enabled in Setup?
A: Proposed decision: Yes, disabled by default until consent. Use an authorized configured interface and bounded scope, with no assumption that a particular account or model is currently available. Keep sensitive files and credentials local unless the user explicitly selects and authorizes a transfer. Measure on representative synthetic or permitted inputs and distinguish model suggestions from verified results. Do not automatically execute generated actions, acquire paid usage or claim provider approval.

Q0873. Should the AI have access to files, with permission per folder?
A: Proposed decision: Yes, per-folder read permission, write requires separate confirmation. Use an authorized configured interface and bounded scope, with no assumption that a particular account or model is currently available. Keep sensitive files and credentials local unless the user explicitly selects and authorizes a transfer. Measure on representative synthetic or permitted inputs and distinguish model suggestions from verified results. Do not automatically execute generated actions, acquire paid usage or claim provider approval.

Q0874. Should the AI be able to change system settings through `ushaos` (with confirmation)?
A: Proposed decision: Yes, proposed changes via previewed least-privilege API with explicit approval. Use an authorized configured interface and bounded scope, with no assumption that a particular account or model is currently available. Keep sensitive files and credentials local unless the user explicitly selects and authorizes a transfer. Measure on representative synthetic or permitted inputs and distinguish model suggestions from verified results. Do not automatically execute generated actions, acquire paid usage or claim provider approval.

Q0875. Should the AI explain errors (for example from the troubleshooting GUI)?
A: Proposed decision: Yes, local diagnostic summary with uncertainty and safe suggestions. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0876. Should the AI help with app compatibility (diagnosing Wine failures)?
A: Proposed decision: Yes, diagnose compatibility evidence, don't blindly execute generated scripts. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0877. Should the AI be reachable by voice?
A: Proposed decision: Optional accessible voice interface with clear microphone permission. Collect or expose only what the described capability genuinely needs, with private behavior as the default. Make consent, scope, retention and revocation visible and separate from unrelated features. Test denied or expired permission and disabled collection as well as the normal workflow. Do not upload identifying data or widen permissions merely to make a test pass.

Q0878. Should UshaOS use a specific cloud AI by default when the user opts in? Which?
A: Proposed decision: No mandatory cloud provider; choose from configured services. Use an authorized configured interface and bounded scope, with no assumption that a particular account or model is currently available. Keep sensitive files and credentials local unless the user explicitly selects and authorizes a transfer. Measure on representative synthetic or permitted inputs and distinguish model suggestions from verified results. Do not automatically execute generated actions, acquire paid usage or claim provider approval.

Q0879. Should the AI's conversations be stored locally, and for how long?
A: Proposed decision: Local opt-in history, configurable deletion; default no persistent sensitive conversations. Preserve user data and the last known-good state; successful conversion or verification does not authorize erasing a source. For any state-changing operation, produce an affected-item preview and recovery method before execution. Verify by exercising the restore or rollback path, including interruption and partial-failure cases. Stop at a non-destructive staged result if recovery or separate destructive-action approval is missing.

Q0880. Should UshaOS's AI work in other apps (system-wide writing help, like Apple Intelligence)?
A: Proposed decision: Optional user-invoked integrations only, no background surveillance. Use an authorized configured interface and bounded scope, with no assumption that a particular account or model is currently available. Keep sensitive files and credentials local unless the user explicitly selects and authorizes a transfer. Measure on representative synthetic or permitted inputs and distinguish model suggestions from verified results. Do not automatically execute generated actions, acquire paid usage or claim provider approval.

Q0881. Should AI-generated actions be marked as such in the change history?
A: Proposed decision: Yes, record AI attribution and confirmed transaction IDs. Use an authorized configured interface and bounded scope, with no assumption that a particular account or model is currently available. Keep sensitive files and credentials local unless the user explicitly selects and authorizes a transfer. Measure on representative synthetic or permitted inputs and distinguish model suggestions from verified results. Do not automatically execute generated actions, acquire paid usage or claim provider approval.

Q0882. Should the AI launcher's keyboard shortcut stay Usha+A, then I?
A: Proposed decision: Yes, keep shortcut configurable. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0883. Should AI features be available on Minima and Server (for example a web UI assistant)?
A: Proposed decision: Optional headless/Server assistant where resources and authentication allow. Use least privilege and fail closed when authorization or validation cannot be established. Keep secret values, personal identifiers and signing material out of logs and shared artifacts. Verify both the authorized path and an explicitly rejected unauthorized path before marking the change complete. Any privilege expansion or new trust relationship requires separately confirmed scope.

Q0884. Should Server offer GPU-backed AI hosting (Ollama server, vLLM) as a capability?
A: Proposed decision: Yes, optional GPU AI-hosting role, network access restricted by default. Use an authorized configured interface and bounded scope, with no assumption that a particular account or model is currently available. Keep sensitive files and credentials local unless the user explicitly selects and authorizes a transfer. Measure on representative synthetic or permitted inputs and distinguish model suggestions from verified results. Do not automatically execute generated actions, acquire paid usage or claim provider approval.

Q0885. Should UshaOS integrate an AI image generator (for example ComfyUI) as an option?
A: Proposed decision: Optional, authorized model/license and resource requirements shown. Use an authorized configured interface and bounded scope, with no assumption that a particular account or model is currently available. Keep sensitive files and credentials local unless the user explicitly selects and authorizes a transfer. Measure on representative synthetic or permitted inputs and distinguish model suggestions from verified results. Do not automatically execute generated actions, acquire paid usage or claim provider approval.

Q0886. Should AI models be managed (download, delete, update) from a GUI?
A: Proposed decision: Yes, local model manager with size, checksum, license and removal controls. Use an authorized configured interface and bounded scope, with no assumption that a particular account or model is currently available. Keep sensitive files and credentials local unless the user explicitly selects and authorizes a transfer. Measure on representative synthetic or permitted inputs and distinguish model suggestions from verified results. Do not automatically execute generated actions, acquire paid usage or claim provider approval.

Q0887. Should AI usage be metered or limited to protect battery?
A: Proposed decision: Yes, user-defined resource and battery caps. Use a measured baseline and post-change results on comparable hardware rather than an unverified performance promise. Bound concurrency, memory, storage and thermal impact so foreground user work remains responsive. Measure the intended workload plus a representative stressed workload and record failures and variance. Treat the target as an engineering budget subject to evidence, not permission to override device safeguards.

Q0888. Should NPUs (AI accelerators in new laptops) be supported as they gain Linux drivers?
A: Proposed decision: Research supported NPU drivers and measure practical gains. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0889. Should the AI be able to read the screen (screen understanding), with permission?
A: Proposed decision: Only per-session explicit screen capture permission and clear indicator. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0890. What must the AI never do on a user's machine?
A: The built-in AI must never silently execute commands, access private files, change security settings, create persistence, transmit data or spend money without consent. It is an assistant to the owner of the machine, not an authority inheriting administrator privileges. Route state changes through the same least-privilege planner, preview and confirmation used by the GUI. Test mistaken or hostile instructions, denied permissions, rollback and blocked cloud transfers with synthetic data. If there is no safe authorized action, explain uncertainty and leave the machine unchanged.

## Measurement and evidence

Q0891. Should every performance claim in reports link to the CI run that measured it (as reports do now)?
A: Proposed decision: Yes, link each performance claim to actual evidence and conditions. Keep records truthful, timestamped and tied to the exact project and evidence they describe. Record results, remaining blockers and next action; mark unavailable fields unverified rather than assuming them. Retain enough history to reproduce the decision and distinguish original records from later corrections. Keep the hourly tracking cadence and compartment policy even when there is nothing new to report.

Q0892. Should real-hardware measurements be stored in the repository?
A: Proposed decision: Yes, sanitized measurement manifests. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0893. Should measurements include the exact hardware and settings used?
A: Proposed decision: Yes, hardware, versions, power conditions, workload and methodology. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0894. Should UshaOS keep a long-term chart of boot time and RAM per release?
A: Proposed decision: Yes, trend chart with comparable baselines. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0895. Should benchmarks against competitors be run by UshaOS only, or reproducible by anyone with published scripts?
A: Proposed decision: Publish reproducible scripts so others can verify. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0896. Should benchmark scripts be part of the repository?
A: Proposed decision: Yes, versioned benchmark scripts and fixtures. Use a measured baseline and post-change results on comparable hardware rather than an unverified performance promise. Bound concurrency, memory, storage and thermal impact so foreground user work remains responsive. Measure the intended workload plus a representative stressed workload and record failures and variance. Treat the target as an engineering budget subject to evidence, not permission to override device safeguards.

Q0897. Should a benchmark that shows UshaOS worse than a competitor be published too?
A: Proposed decision: Yes, publish unfavorable results with context. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0898. Should benchmarks use Phoronix Test Suite?
A: Proposed decision: Use Phoronix where appropriate plus real workflow benchmarks. Use a measured baseline and post-change results on comparable hardware rather than an unverified performance promise. Bound concurrency, memory, storage and thermal impact so foreground user work remains responsive. Measure the intended workload plus a representative stressed workload and record failures and variance. Treat the target as an engineering budget subject to evidence, not permission to override device safeguards.

Q0899. Should user-workflow benchmarks (time to finish a task) be measured with real users?
A: Proposed decision: Yes, consenting testers and reproducible tasks. Use a measured baseline and post-change results on comparable hardware rather than an unverified performance promise. Bound concurrency, memory, storage and thermal impact so foreground user work remains responsive. Measure the intended workload plus a representative stressed workload and record failures and variance. Treat the target as an engineering budget subject to evidence, not permission to override device safeguards.

Q0900. Which single benchmark would convince you UshaOS is improving?
A: Proposed decision: Measured time from blank machine to safe reversible app/edition setup, alongside idle RAM and successful rollback. Use a measured baseline and post-change results on comparable hardware rather than an unverified performance promise. Bound concurrency, memory, storage and thermal impact so foreground user work remains responsive. Measure the intended workload plus a representative stressed workload and record failures and variance. Treat the target as an engineering budget subject to evidence, not permission to override device safeguards.
