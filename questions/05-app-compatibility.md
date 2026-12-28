# 05. Application compatibility (Q0401–Q0500)

Q0401. Which Windows apps must work on UshaOS for you personally? List them.
A: Proposed decision: Prioritize Office/document workflows, engineering/CAD, Windows-only games and essential vendor utilities; owner validates exact app list. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0402. Which macOS apps must work, if any? List them.
A: Proposed decision: No named must-have macOS apps established; research only until a concrete need. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0403. Which Android apps must work, if any? List them.
A: Proposed decision: Prioritize commonly used messaging, productivity and Android-only utilities; test list requires owner confirmation. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0404. Should Wine come pre-installed on the flagship?
A: Proposed decision: Offer Wine through compatibility Setup rather than mandatory background installation. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0405. Should Bottles be the default Windows-app manager, or Lutris, or a UshaOS front end?
A: Proposed decision: Bottles first, Lutris for gaming, unified launcher links. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0406. Should UshaOS build its own compatibility manager GUI, or extend Bottles?
A: Proposed decision: Extend established managers and build a thin UshaOS orchestration interface. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result.

Q0407. Should Proton (Valve's Wine) be usable outside Steam for non-game apps?
A: Proposed decision: Yes where supported and license-compliant; document that Steam-focused Proton may not fit all apps. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0408. Should UshaOS keep a database of tested Windows apps with their status?
A: Proposed decision: Yes, versioned reproducible app compatibility matrix. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0409. If yes, should it reuse WineHQ's AppDB and ProtonDB data (licences permitting)?
A: Proposed decision: Yes, reuse only authorized data and cite versions and provenance. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0410. Should Windows apps run sandboxed (per-app prefixes, no access to home by default)?
A: Proposed decision: Yes, per-app isolated prefixes and least-privilege access. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0411. Should Windows apps get access to the user's Documents folder by default?
A: Proposed decision: No; explicit per-folder grants. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0412. Should Microsoft Office be a target (Office 2016 to 2021 run partly under Wine)?
A: Proposed decision: Yes, test supported legitimately licensed versions and mark gaps. Keep existing rights and restrictions intact while the proposed position is reviewed. Inventory the affected components, terms, attribution and distribution or contribution route. Require an explicit approval record and qualified review where obligations are unclear. Do not describe a proposal, source-visible code or preliminary search as legal clearance.

Q0413. Should Adobe apps (Photoshop, Premiere) be a target, knowing support is poor?
A: Proposed decision: Research and VM fallback; no unsupported full-compatibility promises. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0414. For apps that will not run under Wine, should UshaOS offer a Windows VM (USHA VM) with app integration (like WinApps)?
A: Proposed decision: Yes, USHA VM with explicit user-provided Windows licensing. Keep existing rights and restrictions intact while the proposed position is reviewed. Inventory the affected components, terms, attribution and distribution or contribution route. Require an explicit approval record and qualified review where obligations are unclear. Do not describe a proposal, source-visible code or preliminary search as legal clearance.

Q0415. Should WinApps or a similar "Windows apps in a VM shown as native windows" project be adopted?
A: Proposed decision: Evaluate WinApps or similar lawful licensed integration before building alternatives. Keep existing rights and restrictions intact while the proposed position is reviewed. Inventory the affected components, terms, attribution and distribution or contribution route. Require an explicit approval record and qualified review where obligations are unclear. Do not describe a proposal, source-visible code or preliminary search as legal clearance.

Q0416. Is it acceptable for that approach to need a Windows licence the user provides?
A: Proposed decision: Yes, users must provide legitimate licenses. Keep existing rights and restrictions intact while the proposed position is reviewed. Inventory the affected components, terms, attribution and distribution or contribution route. Require an explicit approval record and qualified review where obligations are unclear. Do not describe a proposal, source-visible code or preliminary search as legal clearance.

Q0417. Should UshaOS help users download Windows installation media for USHA VM?
A: Proposed decision: Guide official Microsoft download sources only. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0418. Should UshaOS help users set up macOS VMs, given Apple's licence allows macOS VMs only on Apple hardware?
A: Proposed decision: Only supported Apple hardware and licensing conditions; no unsupported license bypass. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0419. Should Darling (macOS compatibility) be packaged, knowing it runs mostly command-line apps today?
A: Proposed decision: Offer experimental Darling when available and tested. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0420. Should UshaOS fund or contribute to macOS compatibility research?
A: Proposed decision: Contribute useful research with no spending without authorization. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0421. What counts as "working" for a macOS app: launches, basic use, or full use?
A: Proposed decision: Full intended workflow with known limits; launch alone is not working. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0422. Should "AI-assisted compatibility-layer" projects be evaluated even if young? How young is too young?
A: Proposed decision: Evaluate any maturity level in isolated research; require evidence before adoption. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0423. Should Waydroid be pre-installed on the flagship?
A: Proposed decision: Offer Waydroid as an opt-in capability. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0424. Should Waydroid include Google Play (GApps), with the licence issues that brings, or stay Google-free?
A: Proposed decision: Google-free baseline; GApps only through authorized user-selected mechanism. Keep existing rights and restrictions intact while the proposed position is reviewed. Inventory the affected components, terms, attribution and distribution or contribution route. Require an explicit approval record and qualified review where obligations are unclear. Do not describe a proposal, source-visible code or preliminary search as legal clearance.

Q0425. Should Android apps appear in the Start menu like native apps?
A: Proposed decision: Yes, standard app launcher integration and clear Android label. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0426. Should Android apps be installable from F-Droid in the GUI?
A: Proposed decision: Yes, approved F-Droid sources with signing and permissions. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0427. Should web apps (PWAs) be installable as desktop apps (for example through Brave or Chromium)?
A: Proposed decision: Yes, support trusted PWA installation. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result.

Q0428. Should UshaOS ship a web-app manager (like Linux Mint's Web Apps)?
A: Proposed decision: Offer lightweight web-app manager after browser integration. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0429. Should .lexe apps be treated as first-class next to Flatpak in the app store?
A: Proposed decision: Yes, first-class .LEXE category with trust and permission indicators. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0430. Should .lexe gain a GUI in the compatibility manager?
A: Proposed decision: Yes, .LEXE installation, launch and permissions in manager. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0431. Should the .LEXE runtime version in the image be updated automatically when .LEXE releases?
A: Proposed decision: Only after compatibility and signature verification, version-pinned. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0432. Should .LEXE be enabled by default on the flagship (it is now)?
A: Proposed decision: Yes, retain stable first-class .LEXE support. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0433. Should .LEXE be in Minima?
A: Proposed decision: Optional lightweight runtime capability. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0434. Should .LEXE be in Server?
A: Proposed decision: Optional where there is a concrete server workload. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0435. Should the x86_64-only .LEXE sample be rebuilt for aarch64 by the .LEXE project?
A: Proposed decision: Yes, coordinate ARM64 sample build and verify cross-architecture behavior. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0436. Should containerised apps (Distrobox) be offered for apps from other distributions (Ubuntu, Arch)?
A: Proposed decision: Yes, Distrobox for explicit isolated distribution environments, not a security sandbox by default. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0437. Should Distrobox be pre-installed?
A: Proposed decision: Offer opt-in rather than preinstall. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0438. Should the GUI let users run an Ubuntu or Arch app via Distrobox without the terminal?
A: Proposed decision: Yes, guided container selection and app export. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0439. Should Podman be the container engine, or Docker, or both?
A: Proposed decision: Podman preferred, Docker optional. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0440. Should legacy software (DOS, old Windows) be supported through DOSBox or a VM?
A: Proposed decision: Yes, optional DOSBox or legitimate licensed guest VM. Keep existing rights and restrictions intact while the proposed position is reviewed. Inventory the affected components, terms, attribution and distribution or contribution route. Require an explicit approval record and qualified review where obligations are unclear. Do not describe a proposal, source-visible code or preliminary search as legal clearance.

Q0441. Should classic game emulators (RetroArch) be included or offered?
A: Proposed decision: Offer lawful emulators and user-provided legally obtained content. Keep existing rights and restrictions intact while the proposed position is reviewed. Inventory the affected components, terms, attribution and distribution or contribution route. Require an explicit approval record and qualified review where obligations are unclear. Do not describe a proposal, source-visible code or preliminary search as legal clearance.

Q0442. Should UshaOS run 32-bit Windows apps (needs 32-bit libraries, which Fedora still ships)?
A: Proposed decision: Yes while supported; use isolated compatibility libraries. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0443. Should UshaOS keep 32-bit library support even if Fedora drops it?
A: Proposed decision: Evaluate maintained isolated runtimes rather than fork obsolete libraries. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0444. Should FEX-Emu or Box64 (x86 apps on ARM) be included on ARM editions?
A: Proposed decision: Research FEX or Box64 as optional ARM capability. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0445. Should apps for ARM run on x86 (QEMU user mode) for developers?
A: Proposed decision: Yes, QEMU user mode as a developer capability. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0446. Should the compatibility manager detect which method fits an app (native, Flatpak, Wine, VM) automatically?
A: Proposed decision: Yes, recommend ranked methods and allow user override. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0447. Should the manager download installers from the internet itself (for example from vendor sites)?
A: Proposed decision: Only official or explicitly trusted URLs; show source, checksum and consent. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0448. Should apps that need anti-cheat or DRM be listed as "won't work" with an explanation?
A: Proposed decision: Yes; avoid bypassing anti-cheat or DRM. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0449. Should UshaOS report compatibility results back to upstream databases?
A: Proposed decision: Yes, sanitized opt-in reports and upstream submission rules. Keep records truthful, timestamped and tied to the exact project and evidence they describe. Record results, remaining blockers and next action; mark unavailable fields unverified rather than assuming them. Retain enough history to reproduce the decision and distinguish original records from later corrections. Keep the hourly tracking cadence and compartment policy even when there is nothing new to report.

Q0450. Should users be able to rate app compatibility in the GUI?
A: Proposed decision: Yes, anonymous local ratings and consent for publication. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0451. Should UshaOS test the top Windows apps automatically in CI under Wine?
A: Proposed decision: Automate legal redistributable app tests; proprietary app testing requires licenses and controlled machines. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result.

Q0452. Which Windows apps should be in that automated test set?
A: Proposed decision: Representative open apps, .NET and productivity fixtures plus licensed Office if available. Keep existing rights and restrictions intact while the proposed position is reviewed. Inventory the affected components, terms, attribution and distribution or contribution route. Require an explicit approval record and qualified review where obligations are unclear. Do not describe a proposal, source-visible code or preliminary search as legal clearance.

Q0453. Should compatibility status be shown as tiers (Platinum, Gold, Silver, as ProtonDB does)?
A: Proposed decision: Use clear tested/partial/unsupported statuses with evidence rather than marketing tiers. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0454. Should the compatibility manager also handle native Linux apps from tarballs and AppImages?
A: Proposed decision: Yes, explicit local-source trust and uninstall integration. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0455. Should apps installed through Wine get a proper uninstall entry in the GUI?
A: Proposed decision: Yes, remove app and optionally its data separately. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0456. Should Windows file associations (.docx to the Windows Office) be offered when the Windows app is installed?
A: Proposed decision: Offer per-extension association without overriding defaults. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0457. Should Windows fonts installed by apps be visible to Linux apps?
A: Proposed decision: Only where licensing and explicit user choice allow. Keep existing rights and restrictions intact while the proposed position is reviewed. Inventory the affected components, terms, attribution and distribution or contribution route. Require an explicit approval record and qualified review where obligations are unclear. Do not describe a proposal, source-visible code or preliminary search as legal clearance.

Q0458. Should printer and scanner access work for Windows apps?
A: Proposed decision: Yes where supported with scoped device access. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0459. Should USB devices be passed to Windows apps (for example dongles)?
A: Proposed decision: Yes, explicit typed device passthrough permission. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0460. Should the VM approach pass through a GPU for heavy Windows apps on capable hardware?
A: Proposed decision: Yes as advanced experimental option with IOMMU checks and host recovery. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0461. Should Looking Glass (low-latency VM display) be included for GPU passthrough setups?
A: Proposed decision: Offer Looking Glass after secure validated passthrough. Use a measured baseline and post-change results on comparable hardware rather than an unverified performance promise. Bound concurrency, memory, storage and thermal impact so foreground user work remains responsive. Measure the intended workload plus a representative stressed workload and record failures and variance. Treat the target as an engineering budget subject to evidence, not permission to override device safeguards.

Q0462. Should UshaOS support running Windows games via Steam Proton only, or also via Heroic and Lutris?
A: Proposed decision: Support Steam Proton, Heroic and Lutris as opt-in paths. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0463. Should UshaOS ever ship a Windows binary or DLL from Microsoft? (Licensing would usually forbid it.)
A: Proposed decision: No unauthorized Microsoft binaries; use official lawful user downloads. Keep existing rights and restrictions intact while the proposed position is reviewed. Inventory the affected components, terms, attribution and distribution or contribution route. Require an explicit approval record and qualified review where obligations are unclear. Do not describe a proposal, source-visible code or preliminary search as legal clearance.

Q0464. Should UshaOS ship Microsoft's freely redistributable components (for example Visual C++ runtimes) via winetricks?
A: Proposed decision: Only licensed redistribution or official user-initiated download mechanisms. Keep existing rights and restrictions intact while the proposed position is reviewed. Inventory the affected components, terms, attribution and distribution or contribution route. Require an explicit approval record and qualified review where obligations are unclear. Do not describe a proposal, source-visible code or preliminary search as legal clearance.

Q0465. Should UshaOS run .NET apps natively (Fedora packages .NET)?
A: Proposed decision: Yes, supported upstream .NET packages as optional runtime. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0466. Should Java apps run out of the box (a JRE pre-installed)?
A: Proposed decision: Offer JRE on demand; avoid unnecessary footprint. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0467. Should the flagship include Flatpak runtimes pre-downloaded to save first-launch time?
A: Proposed decision: Precache only popular measured runtimes within ISO budget. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0468. Should UshaOS offer iOS app compatibility research, even though no practical path exists today?
A: Proposed decision: Research only; no promised iOS compatibility. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0469. Should the compatibility manager be part of Setup, or its own app?
A: Proposed decision: Separate Compatibility Center linked from Setup. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0470. What should the compatibility manager be called?
A: Proposed decision: Usha Compatibility Center. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0471. Should compatibility claims in docs and UI be reviewed by a person before publishing?
A: Proposed decision: Yes, require test evidence and human review for public claims. Keep records truthful, timestamped and tied to the exact project and evidence they describe. Record results, remaining blockers and next action; mark unavailable fields unverified rather than assuming them. Retain enough history to reproduce the decision and distinguish original records from later corrections. Keep the hourly tracking cadence and compartment policy even when there is nothing new to report.

Q0472. Should "experimental" compatibility features be hidden behind an option?
A: Proposed decision: Yes, opt-in experimental toggle with rollback. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0473. Should UshaOS prefer Flatpak apps (sandboxed) over RPMs for third-party software?
A: Proposed decision: Prefer verified Flatpak for suitable third-party apps. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0474. Should app permissions (Flatseal-style) be manageable from the GUI?
A: Proposed decision: Yes, show effective permissions and explain exceptions. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0475. Should Flatseal be pre-installed, or should KDE's own Flatpak permissions page be used?
A: Proposed decision: Use KDE permissions baseline; offer Flatseal if it fills gaps. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0476. Should apps from unknown sources show a warning before first run?
A: Proposed decision: Yes, unknown-source warning and explicit trust. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0477. Should UshaOS scan Windows executables for malware before running them (ClamAV)?
A: Proposed decision: Offer optional scanning; treat clean result as not proof of safety. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0478. Should Wine prefixes be backed up with the user's other data?
A: Proposed decision: Yes, user-selected prefix data in backup. Preserve user data and the last known-good state; successful conversion or verification does not authorize erasing a source. For any state-changing operation, produce an affected-item preview and recovery method before execution. Verify by exercising the restore or rollback path, including interruption and partial-failure cases. Stop at a non-destructive staged result if recovery or separate destructive-action approval is missing.

Q0479. Should Windows apps' data be visible in Dolphin in a friendly location (not hidden .wine folders)?
A: Proposed decision: Yes, shortcuts to approved per-app data folders. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0480. Should "Open with Windows app" appear in Dolphin's context menu?
A: Proposed decision: Yes, explicit execution choice after user installs compatible app. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0481. Should Office documents open in a Linux office suite by default, even if a Windows Office is installed?
A: Proposed decision: Yes, default native suite; user can change associations. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0482. Should UshaOS bundle a PDF editor that matches Adobe Acrobat features (for example Okular plus a form tool)?
A: Proposed decision: Offer Okular and specialized lawful PDF tools, avoid claiming Acrobat parity. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0483. Should creative-pro workflows (Blender, DaVinci Resolve) be tested and supported?
A: Proposed decision: Yes, tested creator role supporting documented workloads. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result.

Q0484. DaVinci Resolve needs specific GPU drivers on Linux. Should UshaOS make it work on supported GPUs?
A: Proposed decision: Yes on supported GPUs, user obtained installer and vetted drivers. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0485. Should audio production (Ardour, Bitwig, PipeWire low-latency) be supported as a role?
A: Proposed decision: Yes, optional audio production role. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0486. Should yabridge (Windows VST plugins on Linux) be included for musicians?
A: Proposed decision: Offer yabridge as experimental, licensed plugins only. Keep existing rights and restrictions intact while the proposed position is reviewed. Inventory the affected components, terms, attribution and distribution or contribution route. Require an explicit approval record and qualified review where obligations are unclear. Do not describe a proposal, source-visible code or preliminary search as legal clearance.

Q0487. Should engineering and CAD apps (FreeCAD, KiCad) be pre-installed or offered?
A: Proposed decision: Offer FreeCAD and KiCad in engineering role. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0488. Should scientific tools (Jupyter, R, Octave) be offered as a role?
A: Proposed decision: Yes, opt-in scientific role with reproducible environments. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0489. Should education apps (KDE Edu) be offered as a role?
A: Proposed decision: Yes, opt-in education role. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0490. Should accessibility apps (screen reader, magnifier) be installed by default?
A: Proposed decision: Yes, essential accessibility tools by default. Make the core action usable without relying on a mouse, color alone or undisclosed technical knowledge. Keep labels and status messages explicit, preserve predictable navigation and distinguish reviewed translations from drafts. Verify the relevant workflow with actual assistive technology or a consenting reviewer rather than only computed properties. If human or native-language validation remains unavailable, mark the limitation visibly and keep a usable fallback.

Q0491. Should UshaOS maintain compatibility notes for each audited distribution's killer apps?
A: Proposed decision: Yes, maintain evidence-based notes relevant to UshaOS. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0492. Should apps that only exist for Ubuntu (.deb) be convertible or runnable (Distrobox, alien)?
A: Proposed decision: Prefer isolated Distrobox; do not blindly convert packages that modify system. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0493. Should .deb files open with a double-click and run through Distrobox?
A: Proposed decision: Open package inspector and offer isolated install, never auto-run. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0494. Should UshaOS support Arch's AUR through Distrobox?
A: Proposed decision: Research opt-in AUR containers with untrusted build-script warnings. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0495. Should Nix packages be usable on UshaOS (Nix on Fedora)?
A: Proposed decision: Optional Nix capability, no replacement of Fedora base. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0496. Should Homebrew on Linux be supported?
A: Proposed decision: Optional Homebrew for developer use, isolated from system packages. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0497. Which compatibility layer should get attention first: Windows, Android or macOS?
A: Proposed decision: Windows first, Android second, macOS research third. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0498. What is the one app whose failure would make UshaOS unusable for you?
A: Proposed decision: Owner has not identified a single app; prioritize engineering and school workflows and confirm concrete blockers. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0499. Should the compatibility manager have an "ask the AI" helper for fixing broken apps?
A: Proposed decision: Yes, local opt-in diagnostics with previewed actions only. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0500. Should compatibility work be measured as "percentage of a fixed app list that works"? Who defines the list?
A: Proposed decision: Yes, use a versioned representative app/task list approved by owner and testers. Honor the mini-session and hourly major-session doctrine until an explicit constitutional change is ratified. Record actual attendance, abstentions, votes, scope and provenance rather than fictitious participation. Test eligibility, missed sessions and attempted unauthorized policy changes before relying on a new mechanism. A passed proposal does not expand owner-approved permissions or override safety guardrails.
