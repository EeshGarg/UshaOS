# 07. Security, privacy and recovery (Q0601–Q0700)

Q0601. Should SELinux stay enforcing on every edition, as in Fedora?
A: Proposed decision: Yes, enforcing on every edition by default. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0602. Should UshaOS add its own SELinux policy for its tools, or rely on Fedora's?
A: Proposed decision: Use upstream policy plus narrowly scoped UshaOS policy where needed. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0603. Should Secure Boot be required, recommended, or optional on the flagship?
A: Proposed decision: Recommended and tested, not a deceptive mandatory prerequisite on unsupported hardware. Use least privilege and fail closed when authorization or validation cannot be established. Keep secret values, personal identifiers and signing material out of logs and shared artifacts. Verify both the authorized path and an explicitly rejected unauthorized path before marking the change complete. Any privilege expansion or new trust relationship requires separately confirmed scope.

Q0604. Should UshaOS ever ship its own Secure Boot shim signed by Microsoft? (This needs a formal review process and money.)
A: Proposed decision: Defer own shim; no spending or signing commitments. Use least privilege and fail closed when authorization or validation cannot be established. Keep secret values, personal identifiers and signing material out of logs and shared artifacts. Verify both the authorized path and an explicitly rejected unauthorized path before marking the change complete. Any privilege expansion or new trust relationship requires separately confirmed scope.

Q0605. Until then, is relying on Fedora's signed shim, GRUB and kernel acceptable?
A: Proposed decision: Yes, rely on Fedora-signed components without weakening validation. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0606. Should UshaOS support measured boot and TPM-based disk unlocking?
A: Proposed decision: Yes, optional measured boot and TPM unlock with recovery path. Use a measured baseline and post-change results on comparable hardware rather than an unverified performance promise. Bound concurrency, memory, storage and thermal impact so foreground user work remains responsive. Measure the intended workload plus a representative stressed workload and record failures and variance. Treat the target as an engineering budget subject to evidence, not permission to override device safeguards.

Q0607. Should disk encryption be on by default at install?
A: Proposed decision: Recommend encryption explicitly; make encryption the standard installed-desktop option. Use a measured baseline and post-change results on comparable hardware rather than an unverified performance promise. Bound concurrency, memory, storage and thermal impact so foreground user work remains responsive. Measure the intended workload plus a representative stressed workload and record failures and variance. Treat the target as an engineering budget subject to evidence, not permission to override device safeguards.

Q0608. If encryption is on, should the recovery key be shown, saved to a file, or printed?
A: Proposed decision: Show recovery key for user-managed secure offline storage; never upload by default. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0609. Should UshaOS offer encrypted home directories (systemd-homed)?
A: Proposed decision: Optional encrypted home research, no replacement of reliable full-disk encryption. Use a measured baseline and post-change results on comparable hardware rather than an unverified performance promise. Bound concurrency, memory, storage and thermal impact so foreground user work remains responsive. Measure the intended workload plus a representative stressed workload and record failures and variance. Treat the target as an engineering budget subject to evidence, not permission to override device safeguards.

Q0610. Should the firewall block all incoming connections by default on the flagship?
A: Proposed decision: Yes, deny unsolicited inbound traffic; allow explicit services. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0611. Should SSH be installed but disabled by default on the flagship?
A: Proposed decision: Optional installed SSH client/server; server disabled by default. Use least privilege and fail closed when authorization or validation cannot be established. Keep secret values, personal identifiers and signing material out of logs and shared artifacts. Verify both the authorized path and an explicitly rejected unauthorized path before marking the change complete. Any privilege expansion or new trust relationship requires separately confirmed scope.

Q0612. Should SSH be enabled by default on Server?
A: Proposed decision: Offer secure SSH on Server only after key setup and network scope confirmation. Use least privilege and fail closed when authorization or validation cannot be established. Keep secret values, personal identifiers and signing material out of logs and shared artifacts. Verify both the authorized path and an explicitly rejected unauthorized path before marking the change complete. Any privilege expansion or new trust relationship requires separately confirmed scope.

Q0613. Should password login over SSH be disabled by default on Server (keys only)?
A: Proposed decision: Yes, key-based authentication by default with safe recovery path. Use least privilege and fail closed when authorization or validation cannot be established. Keep secret values, personal identifiers and signing material out of logs and shared artifacts. Verify both the authorized path and an explicitly rejected unauthorized path before marking the change complete. Any privilege expansion or new trust relationship requires separately confirmed scope.

Q0614. Should automatic security updates be on by default?
A: Proposed decision: Yes, automated security updates within configured disruption limits. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0615. Should security updates install without a reboot where possible?
A: Proposed decision: Yes where safe; notify and schedule required reboot. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0616. Should UshaOS publish its own security advisories, or point to Fedora's?
A: Proposed decision: Publish UshaOS-specific advisories and link upstream Fedora advisories. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0617. Should there be a security contact (an email or form) for vulnerability reports?
A: Proposed decision: Yes, documented vulnerability-reporting channel. Keep records truthful, timestamped and tied to the exact project and evidence they describe. Record results, remaining blockers and next action; mark unavailable fields unverified rather than assuming them. Retain enough history to reproduce the decision and distinguish original records from later corrections. Keep the hourly tracking cadence and compartment policy even when there is nothing new to report.

Q0618. Who should receive security reports?
A: Proposed decision: Authorized maintainer/security role; owner must appoint responders. Keep records truthful, timestamped and tied to the exact project and evidence they describe. Record results, remaining blockers and next action; mark unavailable fields unverified rather than assuming them. Retain enough history to reproduce the decision and distinguish original records from later corrections. Keep the hourly tracking cadence and compartment policy even when there is nothing new to report.

Q0619. Should UshaOS have a bug bounty, now or ever?
A: Proposed decision: No paid bounty now; responsible disclosure process first. The controlling assumption is zero new unapproved expenditure. Check actual account terms, usage limits and renewal or incidental costs before activating any service. If the free route is unavailable, document the blocked item and continue safe local preparation. An expenditure, new payment method or contract still needs separate owner authorization.

Q0620. Should UshaOS's own code be audited by an outside party before the first public release?
A: Proposed decision: Seek independent review of critical code before stable release, within approved budget. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0621. Should UshaOS sign its git commits and tags?
A: Proposed decision: Sign release tags and protected commits; verify in release pipeline. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0622. Should CI build provenance (SLSA attestations) be published with ISOs?
A: Proposed decision: Yes, publish verifiable build provenance. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result.

Q0623. Should the SBOM be published with every ISO?
A: Proposed decision: Yes, publish SPDX SBOM for every distributed ISO. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0624. Should the SBOM include vulnerability data (VEX)?
A: Proposed decision: Yes, include validated vulnerability status and rationale for exceptions. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0625. Should UshaOS scan its images for known vulnerabilities in CI (for example with Grype or Trivy)?
A: Proposed decision: Yes, scan build artifacts and record database freshness. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result.

Q0626. Should a failed vulnerability scan block a release?
A: Proposed decision: Block critical exploitable issues and unexplained findings; document reviewed exceptions. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0627. Should UshaOS collect any telemetry at all?
A: Proposed decision: No mandatory telemetry or hidden data collection. Collect or expose only what the described capability genuinely needs, with private behavior as the default. Make consent, scope, retention and revocation visible and separate from unrelated features. Test denied or expired permission and disabled collection as well as the normal workflow. Do not upload identifying data or widen permissions merely to make a test pass.

Q0628. If telemetry exists, should it be opt-in only, with every field documented?
A: Proposed decision: Yes, explicit opt-in with fields, purpose, retention and revoke control. Collect or expose only what the described capability genuinely needs, with private behavior as the default. Make consent, scope, retention and revocation visible and separate from unrelated features. Test denied or expired permission and disabled collection as well as the normal workflow. Do not upload identifying data or widen permissions merely to make a test pass.

Q0629. Should crash reports go anywhere (Fedora's ABRT goes to Fedora)? Should that stay on?
A: Proposed decision: Local crash collection; explicit preview/consent before external submission. Collect or expose only what the described capability genuinely needs, with private behavior as the default. Make consent, scope, retention and revocation visible and separate from unrelated features. Test denied or expired permission and disabled collection as well as the normal workflow. Do not upload identifying data or widen permissions merely to make a test pass.

Q0630. Should UshaOS disable Fedora's "countme" in dnf (anonymous user counting)?
A: Proposed decision: Disable optional user counting by default unless user opts in. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0631. Should UshaOS disable KDE's optional usage statistics (they are off by default)?
A: Proposed decision: Keep KDE usage statistics off by default. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0632. Should the browser be hardened by default (privacy settings, tracker blocking)?
A: Proposed decision: Yes, sensible tracker protection and privacy defaults without breakage. Collect or expose only what the described capability genuinely needs, with private behavior as the default. Make consent, scope, retention and revocation visible and separate from unrelated features. Test denied or expired permission and disabled collection as well as the normal workflow. Do not upload identifying data or widen permissions merely to make a test pass.

Q0633. Should DNS-over-HTTPS or DNS-over-TLS be on by default?
A: Proposed decision: Offer encrypted DNS with local/network compatibility and consent; no hardcoded mandatory provider. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0634. Which DNS provider should be default, if any (system's, Quad9, Cloudflare)?
A: Proposed decision: Use system resolver by default; offer privacy-respecting verified alternatives including user choice. Collect or expose only what the described capability genuinely needs, with private behavior as the default. Make consent, scope, retention and revocation visible and separate from unrelated features. Test denied or expired permission and disabled collection as well as the normal workflow. Do not upload identifying data or widen permissions merely to make a test pass.

Q0635. Should MAC address randomisation for Wi-Fi be on by default?
A: Proposed decision: Yes where supported, per-network exceptions. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0636. Should a VPN client (WireGuard) be pre-installed with a GUI?
A: Proposed decision: Yes, WireGuard client and GUI; no mandatory provider. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0637. Should Tor Browser be offered?
A: Proposed decision: Offer official Tor Browser download as explicit opt-in. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0638. Should the per-app network sandbox block network for new apps by default (deny-by-default)?
A: Proposed decision: Network-deny mode for sandboxed categories; avoid blanket compatibility breakage for trusted system apps. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0639. Should the per-app network sandbox ask the user when an app first connects (like Little Snitch or OpenSnitch)?
A: Proposed decision: Offer explicit per-app prompt policy, with clear decision memory. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0640. Should OpenSnitch be adopted for that, rather than extending ushaos-net?
A: Proposed decision: Evaluate OpenSnitch against existing sandbox enforcement; integrate if superior and well-maintained. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0641. Should camera and microphone use show an indicator and be blockable per app?
A: Proposed decision: Yes, portal-level indicators and per-app permission controls. Collect or expose only what the described capability genuinely needs, with private behavior as the default. Make consent, scope, retention and revocation visible and separate from unrelated features. Test denied or expired permission and disabled collection as well as the normal workflow. Do not upload identifying data or widen permissions merely to make a test pass.

Q0642. Should screen sharing require a portal permission every time (Wayland does this)?
A: Proposed decision: Yes, session-scoped explicit screen-share permission. Collect or expose only what the described capability genuinely needs, with private behavior as the default. Make consent, scope, retention and revocation visible and separate from unrelated features. Test denied or expired permission and disabled collection as well as the normal workflow. Do not upload identifying data or widen permissions merely to make a test pass.

Q0643. Should UshaOS include an antivirus (ClamAV) by default?
A: Proposed decision: Optional scanner, not universal background scanning. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0644. Should UshaOS include a rootkit checker?
A: Proposed decision: Offer optional diagnostic tool with caveats; avoid false reassurance. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0645. Should USB devices be blocked until approved (USBGuard) on any edition?
A: Proposed decision: Optional USBGuard hardening for managed devices. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0646. Should USBGuard be on for Server or Embedded by default?
A: Proposed decision: Opt-in profile for Server/Embedded after required device allowlist is verified. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0647. Should the system lock after failed logins (faillock), and with what limits?
A: Proposed decision: Use upstream faillock defaults or modest rate limit with tested recovery; no lockout escalation loops. Use least privilege and fail closed when authorization or validation cannot be established. Keep secret values, personal identifiers and signing material out of logs and shared artifacts. Verify both the authorized path and an explicitly rejected unauthorized path before marking the change complete. Any privilege expansion or new trust relationship requires separately confirmed scope.

Q0648. Should UshaOS support smart cards and YubiKeys for login?
A: Proposed decision: Yes, standards-based hardware-backed authentication option. Use least privilege and fail closed when authorization or validation cannot be established. Keep secret values, personal identifiers and signing material out of logs and shared artifacts. Verify both the authorized path and an explicitly rejected unauthorized path before marking the change complete. Any privilege expansion or new trust relationship requires separately confirmed scope.

Q0649. Should sudo require a password every time, or cache it for a few minutes (default)?
A: Proposed decision: Short scoped cache as upstream default; sensitive changes reauthenticate. Use least privilege and fail closed when authorization or validation cannot be established. Keep secret values, personal identifiers and signing material out of logs and shared artifacts. Verify both the authorized path and an explicitly rejected unauthorized path before marking the change complete. Any privilege expansion or new trust relationship requires separately confirmed scope.

Q0650. Should the first user be an administrator by default (as Fedora does)?
A: Proposed decision: Yes, initial administrator account with separate privilege elevation. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0651. Should UshaOS create a separate standard (non-admin) account for daily use?
A: Proposed decision: Offer separate standard account and recommend for shared systems. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0652. Should guest accounts be supported?
A: Proposed decision: Optional ephemeral guest mode with no access to other users. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0653. Should UshaOS support Active Directory or FreeIPA domain joining from the GUI?
A: Proposed decision: Yes, optional supported domain join with credential safety. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0654. Should Server support LDAP or SSO for its web UI?
A: Proposed decision: Yes, optional standards-backed LDAP/SSO with local break-glass account. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0655. Should privileged operations in `ushaos` always go through polkit, never sudo?
A: Proposed decision: Polkit for GUI/D-Bus, sudo for explicit CLI admin use; no bypass. Use least privilege and fail closed when authorization or validation cannot be established. Keep secret values, personal identifiers and signing material out of logs and shared artifacts. Verify both the authorized path and an explicitly rejected unauthorized path before marking the change complete. Any privilege expansion or new trust relationship requires separately confirmed scope.

Q0656. Should `ushaos` drop privileges when it does not need root (for example `plan`)?
A: Proposed decision: Yes, least privilege for plan, status and read-only operations. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0657. Should the journaled transaction files be readable by non-root users?
A: Proposed decision: Restrict sensitive journals; expose redacted non-root summaries. Keep records truthful, timestamped and tied to the exact project and evidence they describe. Record results, remaining blockers and next action; mark unavailable fields unverified rather than assuming them. Retain enough history to reproduce the decision and distinguish original records from later corrections. Keep the hourly tracking cadence and compartment policy even when there is nothing new to report.

Q0658. Should transaction journals be signed, so tampering is detectable?
A: Proposed decision: Yes, append-only tamper-evident records for privileged transactions. Keep records truthful, timestamped and tied to the exact project and evidence they describe. Record results, remaining blockers and next action; mark unavailable fields unverified rather than assuming them. Retain enough history to reproduce the decision and distinguish original records from later corrections. Keep the hourly tracking cadence and compartment policy even when there is nothing new to report.

Q0659. Should `ushaos verify` run automatically at boot (as the health check does in tests)?
A: Proposed decision: Lightweight health checks at boot, full integrity checks scheduled or on demand. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result.

Q0660. Should `ushaos verify` results be shown in a GUI notification when something unexpected changes?
A: Proposed decision: Yes, notify with actionable evidence, avoid alarm fatigue. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result.

Q0661. Should restore points (ADR 0011) wait for Fedora's snapm, or should UshaOS ship snapper now?
A: Proposed decision: Evaluate snapm versus Snapper against current Fedora support; choose proven backend via tests. Preserve user data and the last known-good state; successful conversion or verification does not authorize erasing a source. For any state-changing operation, produce an affected-item preview and recovery method before execution. Verify by exercising the restore or rollback path, including interruption and partial-failure cases. Stop at a non-destructive staged result if recovery or separate destructive-action approval is missing.

Q0662. Should restore points be created before every update automatically?
A: Proposed decision: Yes for risky installs/updates where supported and storage permits. Preserve user data and the last known-good state; successful conversion or verification does not authorize erasing a source. For any state-changing operation, produce an affected-item preview and recovery method before execution. Verify by exercising the restore or rollback path, including interruption and partial-failure cases. Stop at a non-destructive staged result if recovery or separate destructive-action approval is missing.

Q0663. How many restore points should be kept?
A: Proposed decision: Keep at least 3 known-good restore points and adaptive storage quota. Preserve user data and the last known-good state; successful conversion or verification does not authorize erasing a source. For any state-changing operation, produce an affected-item preview and recovery method before execution. Verify by exercising the restore or rollback path, including interruption and partial-failure cases. Stop at a non-destructive staged result if recovery or separate destructive-action approval is missing.

Q0664. Should the boot menu list restore points so a broken system can boot an older snapshot?
A: Proposed decision: Yes, verified safe boot recovery entries. Preserve user data and the last known-good state; successful conversion or verification does not authorize erasing a source. For any state-changing operation, produce an affected-item preview and recovery method before execution. Verify by exercising the restore or rollback path, including interruption and partial-failure cases. Stop at a non-destructive staged result if recovery or separate destructive-action approval is missing.

Q0665. Should a broken update roll back automatically if the system fails to boot (greenboot)?
A: Proposed decision: Yes, bounded automatic rollback when tested, with clear logs and manual recovery. Preserve user data and the last known-good state; successful conversion or verification does not authorize erasing a source. For any state-changing operation, produce an affected-item preview and recovery method before execution. Verify by exercising the restore or rollback path, including interruption and partial-failure cases. Stop at a non-destructive staged result if recovery or separate destructive-action approval is missing.

Q0666. Should the recovery environment be on the disk (a recovery partition) or only on the ISO?
A: Proposed decision: Offer on-disk recovery if layout supports it plus signed external rescue media. Use a measured baseline and post-change results on comparable hardware rather than an unverified performance promise. Bound concurrency, memory, storage and thermal impact so foreground user work remains responsive. Measure the intended workload plus a representative stressed workload and record failures and variance. Treat the target as an engineering budget subject to evidence, not permission to override device safeguards.

Q0667. Should "reset to factory" keep user files by default?
A: Proposed decision: Yes, keep files by default; wipe only explicit confirmation. Preserve user data and the last known-good state; successful conversion or verification does not authorize erasing a source. For any state-changing operation, produce an affected-item preview and recovery method before execution. Verify by exercising the restore or rollback path, including interruption and partial-failure cases. Stop at a non-destructive staged result if recovery or separate destructive-action approval is missing.

Q0668. Should UshaOS back up user files before any destructive operation?
A: Proposed decision: Yes, verify a usable backup before destructive data operations. Preserve user data and the last known-good state; successful conversion or verification does not authorize erasing a source. For any state-changing operation, produce an affected-item preview and recovery method before execution. Verify by exercising the restore or rollback path, including interruption and partial-failure cases. Stop at a non-destructive staged result if recovery or separate destructive-action approval is missing.

Q0669. Should the graphics fallback (basic graphics mode) be selected automatically after a failed graphical boot?
A: Proposed decision: Yes after bounded failure detection; display reason and safe escape. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0670. Should UshaOS detect a GPU driver crash and offer to switch drivers at the next boot?
A: Proposed decision: Yes, diagnose and offer validated rollback rather than automatically changing driver. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0671. Should the system keep a "last known good" configuration for drivers?
A: Proposed decision: Yes, store previous signed working driver/config state. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0672. Should kernel crashes (kdump) be collected by default?
A: Proposed decision: Off by default on Desktop; optional bounded local crash dumps for diagnostics. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0673. Should logs be kept for a set period (journald retention)? How long?
A: Proposed decision: Default 30 days bounded by disk quota; redact sensitive info in exports. Keep records truthful, timestamped and tied to the exact project and evidence they describe. Record results, remaining blockers and next action; mark unavailable fields unverified rather than assuming them. Retain enough history to reproduce the decision and distinguish original records from later corrections. Keep the hourly tracking cadence and compartment policy even when there is nothing new to report.

Q0674. Should logs be shareable with one click for support (with personal data removed)?
A: Proposed decision: Yes, preview and explicit consent with redaction. Collect or expose only what the described capability genuinely needs, with private behavior as the default. Make consent, scope, retention and revocation visible and separate from unrelated features. Test denied or expired permission and disabled collection as well as the normal workflow. Do not upload identifying data or widen permissions merely to make a test pass.

Q0675. Should UshaOS run a public status page for its update servers, if any exist?
A: Proposed decision: Yes only if UshaOS actually operates public services. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0676. Should Continuity, USHA VM and the network sandbox each get a threat model document?
A: Proposed decision: Yes, separate threat models plus shared trust-boundary documentation. Use an authorized configured interface and bounded scope, with no assumption that a particular account or model is currently available. Keep sensitive files and credentials local unless the user explicitly selects and authorizes a transfer. Measure on representative synthetic or permitted inputs and distinguish model suggestions from verified results. Do not automatically execute generated actions, acquire paid usage or claim provider approval.

Q0677. Should UshaOS write a threat model for the whole OS before the first release?
A: Proposed decision: Yes, required before stable release. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0678. Should USHA VM guests be isolated from the host network by default?
A: Proposed decision: Yes, NAT or isolated networks by default; explicit bridged access. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0679. Should USHA VM support confidential computing (AMD SEV, Intel TDX) on Server?
A: Proposed decision: Research supported confidential-compute hardware, no unsupported claims. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0680. Should .lexe apps keep their own isolation model, or also use UshaOS's sandbox?
A: Proposed decision: Keep .LEXE isolation, add defense in depth where compatible. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0681. Should Flatpak apps with broad permissions (full home access) show a warning?
A: Proposed decision: Yes, show broad effective permissions and narrower alternatives. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0682. Should UshaOS block known-malicious domains system-wide?
A: Proposed decision: Optional transparent maintained blocklist; don't silently intercept or hardcode censorship. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0683. Should UshaOS support parental controls (Malcontent, time limits, content filters)?
A: Proposed decision: Optional local parental controls with clear account boundaries. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0684. Should UshaOS meet any compliance standard (CIS benchmarks, STIG) for Server?
A: Proposed decision: Map relevant CIS/STIG controls as optional profiles; do not claim certification. Keep existing rights and restrictions intact while the proposed position is reviewed. Inventory the affected components, terms, attribution and distribution or contribution route. Require an explicit approval record and qualified review where obligations are unclear. Do not describe a proposal, source-visible code or preliminary search as legal clearance.

Q0685. Should a hardening profile (CIS level 1) be a capability users can turn on?
A: Proposed decision: Yes, versioned opt-in hardening profile with rollback. Preserve user data and the last known-good state; successful conversion or verification does not authorize erasing a source. For any state-changing operation, produce an affected-item preview and recovery method before execution. Verify by exercising the restore or rollback path, including interruption and partial-failure cases. Stop at a non-destructive staged result if recovery or separate destructive-action approval is missing.

Q0686. Should FIPS mode be supported on Server?
A: Proposed decision: Research supported FIPS validated components; no unsupported certification claim. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0687. Should UshaOS's GitHub repository require two-factor authentication and signed commits for contributors?
A: Proposed decision: Require protected accounts and strong authentication; enforce reviewed signed release changes. Use least privilege and fail closed when authorization or validation cannot be established. Keep secret values, personal identifiers and signing material out of logs and shared artifacts. Verify both the authorized path and an explicitly rejected unauthorized path before marking the change complete. Any privilege expansion or new trust relationship requires separately confirmed scope.

Q0688. Should CI secrets (if any appear) be limited to protected branches?
A: Proposed decision: Yes, least privilege, protected environment and no secrets in untrusted PRs. Use least privilege and fail closed when authorization or validation cannot be established. Keep secret values, personal identifiers and signing material out of logs and shared artifacts. Verify both the authorized path and an explicitly rejected unauthorized path before marking the change complete. Any privilege expansion or new trust relationship requires separately confirmed scope.

Q0689. Should the demo ISO keep being downloadable by anyone signed in to GitHub, or move to a private location?
A: Proposed decision: Keep demos private or share via explicit authorized release policy until sanitized. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0690. Should future demo ISOs be uploaded automatically after every passing run, or only on request?
A: Proposed decision: Create verified local demos automatically; publish only approved artifacts. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0691. Should the demo ISO carry a visible "demo, not for production" notice on the desktop?
A: Proposed decision: Yes, visible demo/non-production designation. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0692. Should UshaOS store anything about users on any server it runs?
A: Proposed decision: None by default; only minimal necessary consented service data. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0693. Should UshaOS have a written privacy policy before the first public release?
A: Proposed decision: Yes, accurate privacy policy before public distribution. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0694. Who should write and approve that privacy policy?
A: Proposed decision: Maintainer drafts; owner and qualified legal/privacy review approve. Collect or expose only what the described capability genuinely needs, with private behavior as the default. Make consent, scope, retention and revocation visible and separate from unrelated features. Test denied or expired permission and disabled collection as well as the normal workflow. Do not upload identifying data or widen permissions merely to make a test pass.

Q0695. Should UshaOS follow GDPR and CCPA requirements from the start?
A: Proposed decision: Design privacy controls early; obtain jurisdiction-specific review before claiming compliance. Keep existing rights and restrictions intact while the proposed position is reviewed. Inventory the affected components, terms, attribution and distribution or contribution route. Require an explicit approval record and qualified review where obligations are unclear. Do not describe a proposal, source-visible code or preliminary search as legal clearance.

Q0696. Should UshaOS support remote wipe for lost laptops (via Continuity)?
A: Proposed decision: Defer remote wipe; destructive remote actions need extremely strong authentication and explicit authorization. Preserve user data and the last known-good state; successful conversion or verification does not authorize erasing a source. For any state-changing operation, produce an affected-item preview and recovery method before execution. Verify by exercising the restore or rollback path, including interruption and partial-failure cases. Stop at a non-destructive staged result if recovery or separate destructive-action approval is missing.

Q0697. Should the system remember Wi-Fi passwords encrypted with the user's login?
A: Proposed decision: Yes, OS keyring with explicit per-user storage controls. Use least privilege and fail closed when authorization or validation cannot be established. Keep secret values, personal identifiers and signing material out of logs and shared artifacts. Verify both the authorized path and an explicitly rejected unauthorized path before marking the change complete. Any privilege expansion or new trust relationship requires separately confirmed scope.

Q0698. Should browser and app passwords be stored in KDE Wallet by default, unlocked at login?
A: Proposed decision: Yes where supported; require appropriate unlock security, not plaintext. Use least privilege and fail closed when authorization or validation cannot be established. Keep secret values, personal identifiers and signing material out of logs and shared artifacts. Verify both the authorized path and an explicitly rejected unauthorized path before marking the change complete. Any privilege expansion or new trust relationship requires separately confirmed scope.

Q0699. Should UshaOS publish a list of every network connection the OS makes by itself (and why)?
A: Proposed decision: Yes, document endpoints, purpose, data and controls. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0700. Which security feature would you most like to show in a demo?
A: Proposed decision: Demonstrate reversible security-conscious transaction and per-app network denial with visible evidence. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.
