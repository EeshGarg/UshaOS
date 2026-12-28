# 03. GUI-first doctrine and system management (Q0201–Q0300)

Q0201. Should every GUI show the exact terminal command it runs, always, or only in an "advanced" view?
A: Proposed decision: Show exact commands in expandable advanced panels with redaction. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0202. Should GUIs let the user copy that command to the clipboard?
A: Proposed decision: Yes, copy sanitized commands without credentials. Collect or expose only what the described capability genuinely needs, with private behavior as the default. Make consent, scope, retention and revocation visible and separate from unrelated features. Test denied or expired permission and disabled collection as well as the normal workflow. Do not upload identifying data or widen permissions merely to make a test pass.

Q0203. Should GUIs keep a visible history of changes they made, with an undo button per change?
A: Proposed decision: Yes, link every change to undo where supported. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0204. Should UshaOS GUIs be written in QML/Kirigami (KDE's modern toolkit), Qt Widgets, or a web toolkit?
A: Proposed decision: QML/Kirigami for new KDE-native interfaces. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0205. May GUIs be written in Python (PySide), or should they be C++ for speed and memory?
A: Proposed decision: Python allowed for prototypes and thin GUIs; optimize measured bottlenecks. Use a measured baseline and post-change results on comparable hardware rather than an unverified performance promise. Bound concurrency, memory, storage and thermal impact so foreground user work remains responsive. Measure the intended workload plus a representative stressed workload and record failures and variance. Treat the target as an engineering budget subject to evidence, not permission to override device safeguards.

Q0206. Should the GUIs work identically on Minima's optional lightweight desktop?
A: Proposed decision: Keep features and API identical, allow lighter rendering on Minima. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0207. Should admin actions in GUIs ask for the password each time (polkit), or remember for a few minutes?
A: Proposed decision: Use polkit with narrowly scoped time-limited authorization. Use least privilege and fail closed when authorization or validation cannot be established. Keep secret values, personal identifiers and signing material out of logs and shared artifacts. Verify both the authorized path and an explicitly rejected unauthorized path before marking the change complete. Any privilege expansion or new trust relationship requires separately confirmed scope.

Q0208. Which actions count as "destructive" and must always ask for confirmation?
A: Proposed decision: Disk writes, deletion, package removal, driver/kernel changes, privilege changes and network exposure require preview and confirmation. Preserve user data and the last known-good state; successful conversion or verification does not authorize erasing a source. For any state-changing operation, produce an affected-item preview and recovery method before execution. Verify by exercising the restore or rollback path, including interruption and partial-failure cases. Stop at a non-destructive staged result if recovery or separate destructive-action approval is missing.

Q0209. Should destructive actions require typing a confirmation word, or is a dialog enough?
A: Proposed decision: Dialog for reversible changes; typed confirmation for irreversible disk/data operations. Use a measured baseline and post-change results on comparable hardware rather than an unverified performance promise. Bound concurrency, memory, storage and thermal impact so foreground user work remains responsive. Measure the intended workload plus a representative stressed workload and record failures and variance. Treat the target as an engineering budget subject to evidence, not permission to override device safeguards.

Q0210. Should every GUI action be reversible from the same GUI where technically possible?
A: Proposed decision: Yes, expose reversible operations and explain when rollback cannot be guaranteed. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0211. Should package management have a UshaOS GUI, or should KDE Discover be extended?
A: Proposed decision: Extend Discover for apps, Control Center for system transactions. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0212. Should the package GUI expose dnf's full power (repos, versions, downgrades, history)?
A: Proposed decision: Expert view for repositories, versions, downgrades and history. Use a measured baseline and post-change results on comparable hardware rather than an unverified performance promise. Bound concurrency, memory, storage and thermal impact so foreground user work remains responsive. Measure the intended workload plus a representative stressed workload and record failures and variance. Treat the target as an engineering budget subject to evidence, not permission to override device safeguards.

Q0213. Should users be able to pin a package version from the GUI?
A: Proposed decision: Yes with dependency and security-update warnings. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0214. Should users be able to see why a package is installed (dependency chain) in the GUI?
A: Proposed decision: Yes, show dependency reasons and explicit versus automatic installs. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0215. Should system updates be fully automatic, automatic with notification, or manual?
A: Proposed decision: Automatic security updates with notice, user-scheduled feature updates. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0216. Should updates install offline (at reboot, as Fedora's Discover does) or live?
A: Proposed decision: Offline for risky system changes; live for safe leaf packages. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0217. Should kernel updates keep the previous kernel bootable, and how many old kernels?
A: Proposed decision: Yes, keep at least two known-good kernels plus current. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0218. Should a kernel manager GUI let users install other kernels (for example LTS, real-time, CachyOS-style)?
A: Proposed decision: Yes as advanced opt-in, signed and supported options only. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0219. Should custom or third-party kernels be supported at all, given Secure Boot signing?
A: Proposed decision: Optional experimental support, never bypass signature checks silently. Use least privilege and fail closed when authorization or validation cannot be established. Keep secret values, personal identifiers and signing material out of logs and shared artifacts. Verify both the authorized path and an explicitly rejected unauthorized path before marking the change complete. Any privilege expansion or new trust relationship requires separately confirmed scope.

Q0220. Should driver installation (NVIDIA, Broadcom Wi-Fi) be a GUI with one button?
A: Proposed decision: Yes, supported driver sources and transactional rollback. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0221. For NVIDIA, should UshaOS use RPM Fusion's akmod packages, or the open kernel modules when supported?
A: Proposed decision: Use supported RPM Fusion packages when opted in; prefer open modules when compatible. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0222. Should Secure Boot key enrolment (MOK) for drivers be guided by a GUI?
A: Proposed decision: Yes, explain MOK enrolment, physical confirmation and recovery. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0223. Should hardware management include firmware updates through a GUI (fwupd is already installed)?
A: Proposed decision: Yes, integrate fwupd with explicit disruptive-update confirmation. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0224. Should virtualization management (USHA VM) stay virt-manager, or get its own GUI sooner?
A: Proposed decision: Build USHA VM's own GUI over libvirt while retaining virt-manager as fallback. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0225. Should container management have a GUI (for example Podman Desktop) on the flagship?
A: Proposed decision: Offer Podman Desktop or equivalent as a capability. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0226. Should Docker (moby-engine) stay pre-installed now that Podman exists, or should one be chosen?
A: Proposed decision: Podman baseline; Docker compatibility opt-in. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0227. Should networking keep KDE's network settings, or get a UshaOS network GUI?
A: Proposed decision: Extend KDE network settings links, avoid duplicating network management. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0228. Should the per-app network sandbox (ushaos-net, ushaos-offline) get a GUI ("block this app from the internet")?
A: Proposed decision: Yes, clear per-app network permission controls with tested enforcement. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0229. Should firewall configuration have a GUI on the desktop (firewalld has firewall-config)?
A: Proposed decision: Yes, integrate established firewalld tools. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0230. Should the firewall be stricter than Fedora's default on the desktop?
A: Proposed decision: Default inbound deny with explicit service exceptions; preserve basic connectivity. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0231. Should storage and partitioning use KDE Partition Manager, or a UshaOS GUI?
A: Proposed decision: Use KDE Partition Manager, integrate safe entry points. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0232. Should the storage GUI manage Btrfs subvolumes, snapshots and quotas?
A: Proposed decision: Yes, expose snapshot and storage features with confirmations. Preserve user data and the last known-good state; successful conversion or verification does not authorize erasing a source. For any state-changing operation, produce an affected-item preview and recovery method before execution. Verify by exercising the restore or rollback path, including interruption and partial-failure cases. Stop at a non-destructive staged result if recovery or separate destructive-action approval is missing.

Q0233. Should the storage GUI manage RAID and LVM?
A: Proposed decision: Yes in expert mode; no automatic RAID or LVM reconfiguration. Use a measured baseline and post-change results on comparable hardware rather than an unverified performance promise. Bound concurrency, memory, storage and thermal impact so foreground user work remains responsive. Measure the intended workload plus a representative stressed workload and record failures and variance. Treat the target as an engineering budget subject to evidence, not permission to override device safeguards.

Q0234. Should disk health (SMART) be monitored and shown in the GUI?
A: Proposed decision: Yes, surface SMART and health warnings plainly. Use a measured baseline and post-change results on comparable hardware rather than an unverified performance promise. Bound concurrency, memory, storage and thermal impact so foreground user work remains responsive. Measure the intended workload plus a representative stressed workload and record failures and variance. Treat the target as an engineering budget subject to evidence, not permission to override device safeguards.

Q0235. Should backup and restore be a GUI built into UshaOS?
A: Proposed decision: Yes, integrate existing backup engines with restore verification. Preserve user data and the last known-good state; successful conversion or verification does not authorize erasing a source. For any state-changing operation, produce an affected-item preview and recovery method before execution. Verify by exercising the restore or rollback path, including interruption and partial-failure cases. Stop at a non-destructive staged result if recovery or separate destructive-action approval is missing.

Q0236. Should backups go to external drives, network shares, cloud storage, or all?
A: Proposed decision: Support local external drives, network shares and opt-in cloud destinations. Preserve user data and the last known-good state; successful conversion or verification does not authorize erasing a source. For any state-changing operation, produce an affected-item preview and recovery method before execution. Verify by exercising the restore or rollback path, including interruption and partial-failure cases. Stop at a non-destructive staged result if recovery or separate destructive-action approval is missing.

Q0237. Should scheduled tasks have a GUI (systemd timers and cron)?
A: Proposed decision: Yes, expose timers with clear schedule and command. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0238. Should a services GUI let users start, stop and disable systemd services?
A: Proposed decision: Yes, with privilege checks and dependency warnings. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0239. Should that services GUI warn before disabling services the system needs?
A: Proposed decision: Yes, block disabling critical services without explicit informed override. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0240. Should power management stay KDE's, or add a UshaOS power profile GUI (tuned, powertop)?
A: Proposed decision: Keep KDE defaults; integrate advanced power profiles where supported. Use a measured baseline and post-change results on comparable hardware rather than an unverified performance promise. Bound concurrency, memory, storage and thermal impact so foreground user work remains responsive. Measure the intended workload plus a representative stressed workload and record failures and variance. Treat the target as an engineering budget subject to evidence, not permission to override device safeguards.

Q0241. Should a battery-health and charge-limit GUI be included for supported laptops?
A: Proposed decision: Yes, hardware-specific supported limits with safe defaults. Use a measured baseline and post-change results on comparable hardware rather than an unverified performance promise. Bound concurrency, memory, storage and thermal impact so foreground user work remains responsive. Measure the intended workload plus a representative stressed workload and record failures and variance. Treat the target as an engineering budget subject to evidence, not permission to override device safeguards.

Q0242. Should performance monitoring include a history (for example last 24 hours) by default?
A: Proposed decision: Yes, bounded local rolling history with opt-out. Use a measured baseline and post-change results on comparable hardware rather than an unverified performance promise. Bound concurrency, memory, storage and thermal impact so foreground user work remains responsive. Measure the intended workload plus a representative stressed workload and record failures and variance. Treat the target as an engineering budget subject to evidence, not permission to override device safeguards.

Q0243. Should a GUI for AI provider configuration exist (choose local or cloud, keys, models)?
A: Proposed decision: Yes, local/cloud provider selector with secure credential handling. Use an authorized configured interface and bounded scope, with no assumption that a particular account or model is currently available. Keep sensitive files and credentials local unless the user explicitly selects and authorizes a transfer. Measure on representative synthetic or permitted inputs and distinguish model suggestions from verified results. Do not automatically execute generated actions, acquire paid usage or claim provider approval.

Q0244. Where should AI provider keys be stored (KDE Wallet, a file, system keyring)?
A: Proposed decision: System keyring or KDE Wallet, never plaintext config. Use least privilege and fail closed when authorization or validation cannot be established. Keep secret values, personal identifiers and signing material out of logs and shared artifacts. Verify both the authorized path and an explicitly rejected unauthorized path before marking the change complete. Any privilege expansion or new trust relationship requires separately confirmed scope.

Q0245. Should a compatibility-layer manager (Wine, Proton, Waydroid, Darling) be one app?
A: Proposed decision: Yes, a shared compatibility manager with independent backends. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0246. Should security configuration (SELinux, firewall, encryption) be in one GUI?
A: Proposed decision: Yes, security dashboard with clear scope and consequences. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0247. Should SELinux denials be explained in plain language in a GUI (setroubleshoot does some)?
A: Proposed decision: Yes, summarize denials without recommending blanket disablement. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0248. Should a troubleshooting GUI collect logs and suggest fixes?
A: Proposed decision: Yes, collect minimal local logs and propose verified fixes. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0249. Should that troubleshooting GUI be able to send a report to UshaOS (with consent)?
A: Proposed decision: Yes only after preview, redaction and explicit consent. Keep records truthful, timestamped and tied to the exact project and evidence they describe. Record results, remaining blockers and next action; mark unavailable fields unverified rather than assuming them. Retain enough history to reproduce the decision and distinguish original records from later corrections. Keep the hourly tracking cadence and compartment policy even when there is nothing new to report.

Q0250. Should a recovery GUI exist that boots from the ISO and repairs an installed system?
A: Proposed decision: Yes, offline recovery environment with read-only diagnostics first. Preserve user data and the last known-good state; successful conversion or verification does not authorize erasing a source. For any state-changing operation, produce an affected-item preview and recovery method before execution. Verify by exercising the restore or rollback path, including interruption and partial-failure cases. Stop at a non-destructive staged result if recovery or separate destructive-action approval is missing.

Q0251. Should system recovery include "reset this PC" (reinstall, keep files) like Windows?
A: Proposed decision: Yes, verified keep-files reinstall only after backup and clear scope. Preserve user data and the last known-good state; successful conversion or verification does not authorize erasing a source. For any state-changing operation, produce an affected-item preview and recovery method before execution. Verify by exercising the restore or rollback path, including interruption and partial-failure cases. Stop at a non-destructive staged result if recovery or separate destructive-action approval is missing.

Q0252. Should `ushaos verify` (integrity check) have a GUI with a "repair" button?
A: Proposed decision: Yes, show integrity results and preview repair transaction. Preserve user data and the last known-good state; successful conversion or verification does not authorize erasing a source. For any state-changing operation, produce an affected-item preview and recovery method before execution. Verify by exercising the restore or rollback path, including interruption and partial-failure cases. Stop at a non-destructive staged result if recovery or separate destructive-action approval is missing.

Q0253. Should repair reinstall packages whose files changed?
A: Proposed decision: Only modified package-owned files after preview; preserve intentional local edits. Preserve user data and the last known-good state; successful conversion or verification does not authorize erasing a source. For any state-changing operation, produce an affected-item preview and recovery method before execution. Verify by exercising the restore or rollback path, including interruption and partial-failure cases. Stop at a non-destructive staged result if recovery or separate destructive-action approval is missing.

Q0254. Should users be able to schedule integrity checks?
A: Proposed decision: Yes, opt-in schedule with bounded resource usage. Use a measured baseline and post-change results on comparable hardware rather than an unverified performance promise. Bound concurrency, memory, storage and thermal impact so foreground user work remains responsive. Measure the intended workload plus a representative stressed workload and record failures and variance. Treat the target as an engineering budget subject to evidence, not permission to override device safeguards.

Q0255. Should the GUI for rebase/debase (switch, revert) be in Setup, or a separate "Editions" app?
A: Proposed decision: Dedicated Editions page in Control Center. Preserve user data and the last known-good state; successful conversion or verification does not authorize erasing a source. For any state-changing operation, produce an affected-item preview and recovery method before execution. Verify by exercising the restore or rollback path, including interruption and partial-failure cases. Stop at a non-destructive staged result if recovery or separate destructive-action approval is missing.

Q0256. Should edition switching show a preview of what will be added and removed?
A: Proposed decision: Always show exact package and capability delta. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0257. Should edition switching estimate download size and time before starting?
A: Proposed decision: Yes, estimates with uncertainty and available space. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0258. Should GUIs work over remote desktop and in browser (Cockpit) as well as locally?
A: Proposed decision: Support local and remote separately using shared backend, with secure authentication. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0259. Should GUIs support keyboard-only operation fully?
A: Proposed decision: Yes, complete keyboard operability. Make the core action usable without relying on a mouse, color alone or undisclosed technical knowledge. Keep labels and status messages explicit, preserve predictable navigation and distinguish reviewed translations from drafts. Verify the relevant workflow with actual assistive technology or a consenting reviewer rather than only computed properties. If human or native-language validation remains unavailable, mark the limitation visibly and keep a usable fallback.

Q0260. Should GUIs support screen readers fully (accessibility tested with Orca)?
A: Proposed decision: Yes, screen reader testing and meaningful accessible names. Make the core action usable without relying on a mouse, color alone or undisclosed technical knowledge. Keep labels and status messages explicit, preserve predictable navigation and distinguish reviewed translations from drafts. Verify the relevant workflow with actual assistive technology or a consenting reviewer rather than only computed properties. If human or native-language validation remains unavailable, mark the limitation visibly and keep a usable fallback.

Q0261. Should GUIs be translated? Which languages first?
A: Proposed decision: English first, prepare internationalization; Spanish and Hindi early, other languages by contributor coverage. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0262. Should GUIs follow KDE's Human Interface Guidelines strictly?
A: Proposed decision: Yes as baseline; document justified accessibility or usability deviations. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0263. Should GUIs have a "simple" and an "expert" mode?
A: Proposed decision: Yes, simple default and expert view. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0264. Should the expert mode be the default for the flagship, given the mandate to expose advanced functionality?
A: Proposed decision: No, discoverable expert mode without overwhelming newcomers. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0265. Should GUI errors show the raw command output, a plain-language summary, or both?
A: Proposed decision: Both, plain-language summary plus expandable redacted output. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0266. Should the CLI get colour, progress bars and interactive prompts, or stay plain?
A: Proposed decision: Color and progress when interactive, stable plain output for scripts. Use an authorized configured interface and bounded scope, with no assumption that a particular account or model is currently available. Keep sensitive files and credentials local unless the user explicitly selects and authorizes a transfer. Measure on representative synthetic or permitted inputs and distinguish model suggestions from verified results. Do not automatically execute generated actions, acquire paid usage or claim provider approval.

Q0267. Should the CLI and GUI share translations?
A: Proposed decision: Yes, common translation catalog. Make the core action usable without relying on a mouse, color alone or undisclosed technical knowledge. Keep labels and status messages explicit, preserve predictable navigation and distinguish reviewed translations from drafts. Verify the relevant workflow with actual assistive technology or a consenting reviewer rather than only computed properties. If human or native-language validation remains unavailable, mark the limitation visibly and keep a usable fallback.

Q0268. Should every CLI command have a `--json` output for scripting?
A: Proposed decision: Yes for commands with structured output and stable schemas. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0269. Should the API have versioning and compatibility guarantees?
A: Proposed decision: Yes, version and deprecate explicitly. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0270. Should a D-Bus service (ushaosd) run all the time, or only on demand?
A: Proposed decision: On-demand activation; no unnecessary resident service. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0271. Should non-admin users be allowed to use parts of the API (for example their own apps)?
A: Proposed decision: Yes for their own authorized resources; admin changes require privileges. Use a measured baseline and post-change results on comparable hardware rather than an unverified performance promise. Bound concurrency, memory, storage and thermal impact so foreground user work remains responsive. Measure the intended workload plus a representative stressed workload and record failures and variance. Treat the target as an engineering budget subject to evidence, not permission to override device safeguards.

Q0272. Should the API support remote calls from the phone (Continuity) for some actions?
A: Proposed decision: Yes for narrow explicit permissions, not unrestricted execution. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0273. Should UshaOS provide a TUI (text interface) for Minima and Server consoles?
A: Proposed decision: Yes, lightweight accessible TUI for headless administration. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0274. Should Server's browser administration require HTTPS with a real certificate, or allow self-signed?
A: Proposed decision: HTTPS with trusted cert preferred; self-signed acceptable only with verified fingerprint and documented limitations. Use least privilege and fail closed when authorization or validation cannot be established. Keep secret values, personal identifiers and signing material out of logs and shared artifacts. Verify both the authorized path and an explicitly rejected unauthorized path before marking the change complete. Any privilege expansion or new trust relationship requires separately confirmed scope.

Q0275. Should browser administration be reachable from the internet, or local network only by default?
A: Proposed decision: LAN only by default; no public exposure without separate configuration. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0276. Should browser administration support two-factor authentication?
A: Proposed decision: Yes, use established MFA mechanisms. Use least privilege and fail closed when authorization or validation cannot be established. Keep secret values, personal identifiers and signing material out of logs and shared artifacts. Verify both the authorized path and an explicitly rejected unauthorized path before marking the change complete. Any privilege expansion or new trust relationship requires separately confirmed scope.

Q0277. Should Cockpit (if chosen) be enabled by default on Server?
A: Proposed decision: Install capability, opt in to listening and configure authentication. Use least privilege and fail closed when authorization or validation cannot be established. Keep secret values, personal identifiers and signing material out of logs and shared artifacts. Verify both the authorized path and an explicitly rejected unauthorized path before marking the change complete. Any privilege expansion or new trust relationship requires separately confirmed scope.

Q0278. Should Cockpit be available on the flagship too, for managing it from another device?
A: Proposed decision: Optional only. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0279. Should UshaOS GUIs be signed or verified in any way?
A: Proposed decision: Verify signed packaged binaries and dependencies; no bespoke signing if RPM trust suffices. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0280. Should GUIs check for UshaOS updates themselves, or leave that to the system updater?
A: Proposed decision: Use the system updater as the single source of truth. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0281. Should there be a "settings sync" between machines (Continuity) for UshaOS settings?
A: Proposed decision: Yes, opt-in selective peer-to-peer settings sync. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0282. Should settings be exportable to a file and importable on another machine?
A: Proposed decision: Yes, versioned export excluding secrets and machine-specific identifiers. Use least privilege and fail closed when authorization or validation cannot be established. Keep secret values, personal identifiers and signing material out of logs and shared artifacts. Verify both the authorized path and an explicitly rejected unauthorized path before marking the change complete. Any privilege expansion or new trust relationship requires separately confirmed scope.

Q0283. Should the whole system configuration be describable in one file (declarative, like NixOS) that `ushaos` applies?
A: Proposed decision: Yes, declarative system intent that produces a reviewable transaction. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0284. If declarative configuration is wanted, should it extend the existing profile TOML format?
A: Proposed decision: Extend TOML with explicit schema and migration tests. Preserve user data and the last known-good state; successful conversion or verification does not authorize erasing a source. For any state-changing operation, produce an affected-item preview and recovery method before execution. Verify by exercising the restore or rollback path, including interruption and partial-failure cases. Stop at a non-destructive staged result if recovery or separate destructive-action approval is missing.

Q0285. Should users be able to write their own local profile on top of an edition?
A: Proposed decision: Yes, local profiles are first-class. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0286. Should the GUI generate such a local profile from the user's choices?
A: Proposed decision: Yes, show and export the generated diff. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0287. Should the GUI show a diff between the current system and the profile ("drift")?
A: Proposed decision: Yes, report drift and distinguish local choices from unexpected changes. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0288. Should drift be corrected automatically, or only reported?
A: Proposed decision: Report and preview correction; no silent overwrite. Keep records truthful, timestamped and tied to the exact project and evidence they describe. Record results, remaining blockers and next action; mark unavailable fields unverified rather than assuming them. Retain enough history to reproduce the decision and distinguish original records from later corrections. Keep the hourly tracking cadence and compartment policy even when there is nothing new to report.

Q0289. Should every GUI have a matching section in the user documentation?
A: Proposed decision: Yes, include examples and failure/recovery behavior. Keep records truthful, timestamped and tied to the exact project and evidence they describe. Record results, remaining blockers and next action; mark unavailable fields unverified rather than assuming them. Retain enough history to reproduce the decision and distinguish original records from later corrections. Keep the hourly tracking cadence and compartment policy even when there is nothing new to report.

Q0290. Where should user documentation live: a website, built into the system, or both?
A: Proposed decision: Both online and offline docs. Keep records truthful, timestamped and tied to the exact project and evidence they describe. Record results, remaining blockers and next action; mark unavailable fields unverified rather than assuming them. Retain enough history to reproduce the decision and distinguish original records from later corrections. Keep the hourly tracking cadence and compartment policy even when there is nothing new to report.

Q0291. Should documentation be in the KDE Help Center?
A: Proposed decision: Yes, link local UshaOS help from KDE. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0292. Should the terminal-command display use bash syntax, or a neutral form?
A: Proposed decision: Bash commands where exact; structured neutral representation when shell-dependent. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0293. Should GUIs log what they did to the system journal with a UshaOS tag?
A: Proposed decision: Yes, redact secrets and record transaction IDs. Use least privilege and fail closed when authorization or validation cannot be established. Keep secret values, personal identifiers and signing material out of logs and shared artifacts. Verify both the authorized path and an explicitly rejected unauthorized path before marking the change complete. Any privilege expansion or new trust relationship requires separately confirmed scope.

Q0294. Should UshaOS GUIs be offered upstream to KDE where they are generic?
A: Proposed decision: Yes, contribute generic work upstream. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0295. Should UshaOS contribute its improvements to Cockpit upstream?
A: Proposed decision: Yes, submit compatible enhancements upstream. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0296. Should UshaOS contribute to Discover rather than build its own store?
A: Proposed decision: Yes, extend Discover instead of cloning it. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0297. How much engineering time should go to GUIs versus new capabilities, as a rough ratio?
A: Proposed decision: Roughly 50% usability and GUI, 40% capability/backend, 10% research; adjust based on blockers. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0298. Which single GUI should be built first?
A: Proposed decision: Graphical Editions and reversible transaction controls. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0299. Which current terminal-only task frustrates you most and should get a GUI soonest?
A: Proposed decision: Proposed priority is safe GUI rebase/debase and capability management; ask the owner for personal confirmation. Preserve user data and the last known-good state; successful conversion or verification does not authorize erasing a source. For any state-changing operation, produce an affected-item preview and recovery method before execution. Verify by exercising the restore or rollback path, including interruption and partial-failure cases. Stop at a non-destructive staged result if recovery or separate destructive-action approval is missing.

Q0300. Should "the terminal is a choice" be tested by a user who never opens a terminal? Who would that tester be?
A: Proposed decision: Yes, recruit a consenting nontechnical tester; no particular person is committed. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result.
