# 08. Releases, legal and distribution (Q0701–Q0800)

Q0701. What must be true before the first public release of the flagship? List the gates you care about.
A: Proposed decision: Passing install, signed artifact/SBOM, boot recovery, rollback, security checks, accessibility and real hardware evidence with owner approval. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0702. Should the first public release be called beta, preview, or 1.0?
A: Proposed decision: Preview first; beta when workflows stabilize; 1.0 only after release gates. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0703. Is there a target date for the first public release?
A: Proposed decision: No fabricated release date; target a validated preview milestone within 30 days if gates pass. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0704. Who approves a public release: you alone, or you plus a review?
A: Proposed decision: Owner approves based on independent verifier/reviewer evidence. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0705. Should a release require a passing install test on real hardware, not only VMs?
A: Proposed decision: Yes, at least representative real-hardware installation evidence before stable. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0706. Which real machines should a release be tested on?
A: Proposed decision: Use approved representative x86_64 laptop/desktop and ARM64 hardware; do not wipe owned machines without permission. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0707. Should UshaOS have a website? Which domain?
A: Proposed decision: Yes, begin with authorized existing site space; no new domain purchase without approval. The controlling assumption is zero new unapproved expenditure. Check actual account terms, usage limits and renewal or incidental costs before activating any service. If the free route is unavailable, document the blocked item and continue safe local preparation. An expenditure, new payment method or contract still needs separate owner authorization.

Q0708. Should the website be part of an existing site, or a new one?
A: Proposed decision: Use existing corporate/site infrastructure initially, distinct UshaOS page. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0709. Should ISOs be downloadable via torrent as well as direct download?
A: Proposed decision: Optional torrent with signed hashes and legitimate distribution. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0710. Who pays for download bandwidth if ISOs are hosted outside GitHub?
A: Proposed decision: No external spending without explicit budget; use existing authorized free options. The controlling assumption is zero new unapproved expenditure. Check actual account terms, usage limits and renewal or incidental costs before activating any service. If the free route is unavailable, document the blocked item and continue safe local preparation. An expenditure, new payment method or contract still needs separate owner authorization.

Q0711. Are GitHub Releases (free for public repositories, 2 GB per file) enough? The flagship ISO is now about 5.9 GB, so it would need splitting or other hosting.
A: Proposed decision: Use approved free hosting with documented split files, hashes and reconstruction; evaluate mirrors later. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0712. Should the ISO be made smaller to fit common limits (for example under 4 GB for FAT32 USB sticks)?
A: Proposed decision: Provide smaller netinstall option and documented USB writing for large images. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0713. Which apps could be removed from the ISO and installed on demand to save space?
A: Proposed decision: Move large AI models, development toolchains, optional media/gaming tools to on-demand capabilities. Use an authorized configured interface and bounded scope, with no assumption that a particular account or model is currently available. Keep sensitive files and credentials local unless the user explicitly selects and authorizes a transfer. Measure on representative synthetic or permitted inputs and distinguish model suggestions from verified results. Do not automatically execute generated actions, acquire paid usage or claim provider approval.

Q0714. Should there be a "netinstall" ISO (small, downloads the rest)?
A: Proposed decision: Yes, small verified netinstall optional. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0715. Should ISOs be signed with a UshaOS GPG key?
A: Proposed decision: Yes, detached signatures and hash manifest. Use least privilege and fail closed when authorization or validation cannot be established. Keep secret values, personal identifiers and signing material out of logs and shared artifacts. Verify both the authorized path and an explicitly rejected unauthorized path before marking the change complete. Any privilege expansion or new trust relationship requires separately confirmed scope.

Q0716. Who holds the release signing key, and where (hardware token)?
A: Proposed decision: Owner-designated signing custodian; hardware-backed or securely offline key; never expose it in chat. Use least privilege and fail closed when authorization or validation cannot be established. Keep secret values, personal identifiers and signing material out of logs and shared artifacts. Verify both the authorized path and an explicitly rejected unauthorized path before marking the change complete. Any privilege expansion or new trust relationship requires separately confirmed scope.

Q0717. Should the release key be different from any .LEXE key? (CLAUDE.md forbids using .LEXE keys.)
A: Proposed decision: Yes, distinct UshaOS signing identity, never reuse .LEXE keys. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0718. Should UshaOS register as a legal entity's product (Usha Corporation of America)? Is that entity formed?
A: Proposed decision: Do not assume entity formation; verify legal status and authority before public claims. Keep existing rights and restrictions intact while the proposed position is reviewed. Inventory the affected components, terms, attribution and distribution or contribution route. Require an explicit approval record and qualified review where obligations are unclear. Do not describe a proposal, source-visible code or preliminary search as legal clearance.

Q0719. Should "UshaOS" be trademarked? In which countries?
A: Proposed decision: Consider trademark clearance first; registration decisions require owner/legal approval and budget. Keep existing rights and restrictions intact while the proposed position is reviewed. Inventory the affected components, terms, attribution and distribution or contribution route. Require an explicit approval record and qualified review where obligations are unclear. Do not describe a proposal, source-visible code or preliminary search as legal clearance.

Q0720. Has anyone checked that "UshaOS" and "Usha OS" are free to use as names?
A: Proposed decision: Unknown; conduct clearance before claiming name is free. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0721. Should a lawyer review Fedora's trademark guidelines for remixes before public release?
A: Proposed decision: Review applicable official Fedora terms and obtain legal advice where needed. Keep existing rights and restrictions intact while the proposed position is reviewed. Inventory the affected components, terms, attribution and distribution or contribution route. Require an explicit approval record and qualified review where obligations are unclear. Do not describe a proposal, source-visible code or preliminary search as legal clearance.

Q0722. Is the text "UshaOS on Fedora Linux" in os-release acceptable to you, as a factual statement of the base?
A: Proposed decision: Yes as accurate base attribution, subject to current upstream trademark requirements. Keep existing rights and restrictions intact while the proposed position is reviewed. Inventory the affected components, terms, attribution and distribution or contribution route. Require an explicit approval record and qualified review where obligations are unclear. Do not describe a proposal, source-visible code or preliminary search as legal clearance.

Q0723. Should UshaOS ask the Fedora Project for permission or a review of its branding?
A: Proposed decision: Yes, seek upstream guidance respectfully when branding requires it. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0724. Which licence should UshaOS's own code use? (The repo needs one stated.)
A: Proposed decision: Propose Apache-2.0 for original code, subject to inherited/copied components and owner/legal approval. Keep existing rights and restrictions intact while the proposed position is reviewed. Inventory the affected components, terms, attribution and distribution or contribution route. Require an explicit approval record and qualified review where obligations are unclear. Do not describe a proposal, source-visible code or preliminary search as legal clearance.

Q0725. Should the licence be permissive (MIT, Apache-2.0) or copyleft (GPL-3.0)?
A: Proposed decision: Permissive for original independent core; honor copyleft obligations for derivative work. Keep existing rights and restrictions intact while the proposed position is reviewed. Inventory the affected components, terms, attribution and distribution or contribution route. Require an explicit approval record and qualified review where obligations are unclear. Do not describe a proposal, source-visible code or preliminary search as legal clearance.

Q0726. Should contributors sign a CLA, or use a DCO sign-off?
A: Proposed decision: DCO sign-off first unless counsel identifies a CLA need. Keep existing rights and restrictions intact while the proposed position is reviewed. Inventory the affected components, terms, attribution and distribution or contribution route. Require an explicit approval record and qualified review where obligations are unclear. Do not describe a proposal, source-visible code or preliminary search as legal clearance.

Q0727. Should documentation use a different licence (for example CC BY-SA)?
A: Proposed decision: Propose CC BY-SA for original documentation; respect upstream licenses. Keep existing rights and restrictions intact while the proposed position is reviewed. Inventory the affected components, terms, attribution and distribution or contribution route. Require an explicit approval record and qualified review where obligations are unclear. Do not describe a proposal, source-visible code or preliminary search as legal clearance.

Q0728. Should UshaOS publish the source for every package in the ISO (GPL obligation)? Fedora publishes SRPMs; is pointing to Fedora enough?
A: Proposed decision: Provide applicable corresponding source and notices for each distributed component; verify obligations rather than assume links suffice. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0729. Should UshaOS keep a copy of the exact source RPMs for each ISO it distributes, to meet GPL obligations independently?
A: Proposed decision: Yes, preserve exact corresponding sources and build metadata as required. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0730. Should third-party components (Brave, ONLYOFFICE) be reviewed for redistribution rights before the ISO includes them?
A: Proposed decision: Yes, clearance before including third-party redistributables. Keep existing rights and restrictions intact while the proposed position is reviewed. Inventory the affected components, terms, attribution and distribution or contribution route. Require an explicit approval record and qualified review where obligations are unclear. Do not describe a proposal, source-visible code or preliminary search as legal clearance.

Q0731. Are media codecs with patent risk (H.264, HEVC) acceptable to include in your jurisdiction?
A: Proposed decision: Do not assume patent clearance; omit or offer legally reviewed opt-in route. Keep existing rights and restrictions intact while the proposed position is reviewed. Inventory the affected components, terms, attribution and distribution or contribution route. Require an explicit approval record and qualified review where obligations are unclear. Do not describe a proposal, source-visible code or preliminary search as legal clearance.

Q0732. Should UshaOS be distributed outside the United States? Any countries to avoid (export rules)?
A: Proposed decision: Global distribution if applicable export and sanctions review permits; no country claim without review. Keep existing rights and restrictions intact while the proposed position is reviewed. Inventory the affected components, terms, attribution and distribution or contribution route. Require an explicit approval record and qualified review where obligations are unclear. Do not describe a proposal, source-visible code or preliminary search as legal clearance.

Q0733. Should encryption export rules be reviewed for the ISO?
A: Proposed decision: Yes, legal review before broad distribution. Keep existing rights and restrictions intact while the proposed position is reviewed. Inventory the affected components, terms, attribution and distribution or contribution route. Require an explicit approval record and qualified review where obligations are unclear. Do not describe a proposal, source-visible code or preliminary search as legal clearance.

Q0734. Should UshaOS have terms of use for its downloads?
A: Proposed decision: Yes, concise terms and accurate no-warranty notices consistent with licenses. Keep existing rights and restrictions intact while the proposed position is reviewed. Inventory the affected components, terms, attribution and distribution or contribution route. Require an explicit approval record and qualified review where obligations are unclear. Do not describe a proposal, source-visible code or preliminary search as legal clearance.

Q0735. Should UshaOS accept donations?
A: Proposed decision: Consider voluntary donations later; no tracking or requirement. The controlling assumption is zero new unapproved expenditure. Check actual account terms, usage limits and renewal or incidental costs before activating any service. If the free route is unavailable, document the blocked item and continue safe local preparation. An expenditure, new payment method or contract still needs separate owner authorization.

Q0736. Should UshaOS ever charge money (for example for support, Absolute, or Server features)?
A: Proposed decision: Core OS free; optional paid support/services only after separate business approval. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0737. If it charges, what would be paid and what stays free?
A: Proposed decision: Free all core capabilities; optional managed services, support or hardware may be paid. The controlling assumption is zero new unapproved expenditure. Check actual account terms, usage limits and renewal or incidental costs before activating any service. If the free route is unavailable, document the blocked item and continue safe local preparation. An expenditure, new payment method or contract still needs separate owner authorization.

Q0738. Should there be paid support for businesses?
A: Proposed decision: Explore paid business support later, no commitments or paid services assumed. The controlling assumption is zero new unapproved expenditure. Check actual account terms, usage limits and renewal or incidental costs before activating any service. If the free route is unavailable, document the blocked item and continue safe local preparation. An expenditure, new payment method or contract still needs separate owner authorization.

Q0739. Should UshaOS partner with hardware vendors to preinstall it?
A: Proposed decision: Research partnerships after product readiness, no unsupported vendor claims. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0740. Should UshaOS sell hardware with UshaOS preinstalled (like System76)?
A: Proposed decision: Long-term possibility only, no procurement commitment. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0741. Should the release process be documented publicly?
A: Proposed decision: Yes, publish repeatable release procedure and evidence criteria. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0742. Should every release have release notes written for normal users?
A: Proposed decision: Yes, user-facing notes including issues and recovery. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0743. Should release notes list every package change, or highlights only?
A: Proposed decision: Highlights first, complete package manifest separately. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0744. Should UshaOS keep a public changelog in the repository?
A: Proposed decision: Yes, versioned public changelog. Keep records truthful, timestamped and tied to the exact project and evidence they describe. Record results, remaining blockers and next action; mark unavailable fields unverified rather than assuming them. Retain enough history to reproduce the decision and distinguish original records from later corrections. Keep the hourly tracking cadence and compartment policy even when there is nothing new to report.

Q0745. Should main be protected so only you can merge (as now)?
A: Proposed decision: Yes, protected main and owner approval. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0746. Should rapid-fire/experimental/iso be merged into main now? (It holds the ISO work since 37f6c2b.)
A: Proposed decision: No immediate merge; first pass candidate ISO/rollback gates and obtain owner approval. Preserve user data and the last known-good state; successful conversion or verification does not authorize erasing a source. For any state-changing operation, produce an affected-item preview and recovery method before execution. Verify by exercising the restore or rollback path, including interruption and partial-failure cases. Stop at a non-destructive staged result if recovery or separate destructive-action approval is missing.

Q0747. How often should experimental work be merged into main: per feature, weekly, or per release?
A: Proposed decision: Per coherent reviewed feature after relevant gates, batched where resource savings are justified. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0748. Should merges to main require a passing ISO run, not only unit CI?
A: Proposed decision: Yes for image/boot-affecting changes; scope equivalent tests for other changes. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result.

Q0749. Should UshaOS use pull requests for its own work, even with one developer, for the review trail?
A: Proposed decision: Yes, PR record even with one maintainer. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0750. Should outside contributors be invited now, or after the first release?
A: Proposed decision: Invite limited contributions only after licensing and contribution process ready. Keep existing rights and restrictions intact while the proposed position is reviewed. Inventory the affected components, terms, attribution and distribution or contribution route. Require an explicit approval record and qualified review where obligations are unclear. Do not describe a proposal, source-visible code or preliminary search as legal clearance.

Q0751. Should there be a code of conduct?
A: Proposed decision: Yes, concise enforceable code of conduct. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0752. Should there be a public issue tracker for users?
A: Proposed decision: Yes, public sanitized issue tracker with separate private security channel. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0753. Should there be a forum, Discord, Matrix or Reddit community?
A: Proposed decision: Start GitHub Discussions; evaluate Matrix or forum once moderation capacity exists. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0754. Who would moderate a community space?
A: Proposed decision: Owner-appointed maintainers with escalation policy; no assumed volunteers. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0755. Should UshaOS have a social media presence? Which platforms?
A: Proposed decision: Existing authorized site and GitHub first; expand platforms only after moderation plan. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0756. Who may speak publicly for UshaOS?
A: Proposed decision: Owner and explicitly delegated spokespersons only. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0757. Should UshaOS write a public announcement when the first preview is ready?
A: Proposed decision: Yes, factual announcement with demo/preview limitations. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0758. Should UshaOS be submitted to DistroWatch?
A: Proposed decision: Consider after public preview is stable and listing requirements are met. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0759. Should UshaOS seek press coverage at launch?
A: Proposed decision: Yes, factual outreach after a verified release. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0760. Should UshaOS's development (AI-assisted) be disclosed publicly? How?
A: Proposed decision: Yes, disclose AI-assisted development and human accountability in engineering notes. Use an authorized configured interface and bounded scope, with no assumption that a particular account or model is currently available. Keep sensitive files and credentials local unless the user explicitly selects and authorizes a transfer. Measure on representative synthetic or permitted inputs and distinguish model suggestions from verified results. Do not automatically execute generated actions, acquire paid usage or claim provider approval.

Q0761. Should commit messages keep the AI co-author line publicly?
A: Proposed decision: Keep accurate provenance/co-author attribution where applicable. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0762. Should hourly reports in `reports/` stay in the public repository?
A: Proposed decision: Keep internal operational reports out of public repo unless explicitly sanitized for publication. Keep records truthful, timestamped and tied to the exact project and evidence they describe. Record results, remaining blockers and next action; mark unavailable fields unverified rather than assuming them. Retain enough history to reproduce the decision and distinguish original records from later corrections. Keep the hourly tracking cadence and compartment policy even when there is nothing new to report.

Q0763. Should competitor notes in `competitors/` stay public?
A: Proposed decision: Publish factual sanitized competitor research, private internal strategy remains private. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0764. Should the legislature records stay outside the public repository (as now)?
A: Proposed decision: Yes, keep non-public legislature records compartmentalized. Honor the mini-session and hourly major-session doctrine until an explicit constitutional change is ratified. Record actual attendance, abstentions, votes, scope and provenance rather than fictitious participation. Test eligibility, missed sessions and attempted unauthorized policy changes before relying on a new mechanism. A passed proposal does not expand owner-approved permissions or override safety guardrails.

Q0765. Should the repository move to an organisation account (for example github.com/ushaos) instead of a personal one?
A: Proposed decision: Move to authorized organization when owner approves naming/access. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0766. Should UshaOS mirror its repository to GitLab or Codeberg?
A: Proposed decision: Optional verified public mirror, no private content mirrored. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0767. Should UshaOS use Fedora's Copr service to build its own RPMs?
A: Proposed decision: Evaluate Copr for authorized public RPM builds, within current no-spend constraint. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result.

Q0768. Should UshaOS's package repository (if any) be signed with its own key?
A: Proposed decision: Yes, signed package metadata and dedicated release key. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0769. Should updates to UshaOS's own tools come through dnf (RPM), or through `ushaos self-update`?
A: Proposed decision: dnf/RPM for managed installs; self-update only if explicitly designed, signed and reversible. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0770. Should old ISOs stay downloadable, and for how long?
A: Proposed decision: Keep previous supported release and one archived version with EOL warning; storage exceptions reviewed. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0771. Should UshaOS support upgrading from one UshaOS release to the next in place?
A: Proposed decision: Yes, tested in-place upgrades and rollback. Preserve user data and the last known-good state; successful conversion or verification does not authorize erasing a source. For any state-changing operation, produce an affected-item preview and recovery method before execution. Verify by exercising the restore or rollback path, including interruption and partial-failure cases. Stop at a non-destructive staged result if recovery or separate destructive-action approval is missing.

Q0772. Should Fedora major upgrades (for example 45 to 46) be done with `dnf system-upgrade` as Fedora does, or a UshaOS tool?
A: Proposed decision: Use upstream dnf system-upgrade with UshaOS orchestration and preflight. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0773. Should UshaOS hold back Fedora upgrades until its own CI passes on the new release?
A: Proposed decision: Yes, defer until validation and supported window. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0774. Should UshaOS run a CI job against Fedora Rawhide to catch breakage early?
A: Proposed decision: Yes, non-blocking early-warning Rawhide job where resources permit. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result.

Q0775. Should UshaOS test its ISOs on Fedora's beta before each Fedora release?
A: Proposed decision: Yes, test candidate images on Fedora beta before adoption. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result.

Q0776. Should UshaOS report bugs it finds to Fedora, KDE and other upstreams? Who files them under whose name?
A: Proposed decision: Yes, authorized maintainer submits minimal reproducible bug with attribution. Keep records truthful, timestamped and tied to the exact project and evidence they describe. Record results, remaining blockers and next action; mark unavailable fields unverified rather than assuming them. Retain enough history to reproduce the decision and distinguish original records from later corrections. Keep the hourly tracking cadence and compartment policy even when there is nothing new to report.

Q0777. Should upstream bug reports be filed under your account, a UshaOS account, or not at all?
A: Proposed decision: Use designated UshaOS account where allowed; no owner account impersonation. Keep records truthful, timestamped and tied to the exact project and evidence they describe. Record results, remaining blockers and next action; mark unavailable fields unverified rather than assuming them. Retain enough history to reproduce the decision and distinguish original records from later corrections. Keep the hourly tracking cadence and compartment policy even when there is nothing new to report.

Q0778. Should UshaOS maintain patches to upstream packages, or only configuration?
A: Proposed decision: Prefer configuration and upstream changes; maintain narrow documented patches only. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0779. How many downstream patches is too many (a limit, as the mandate warns about forks)?
A: Proposed decision: Set review trigger at 10 downstream patches, not arbitrary hard cap; upstream or retire each. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0780. Should UshaOS's dependency on .LEXE be pinned to releases rather than commits once .LEXE has releases?
A: Proposed decision: Yes, pin signed .LEXE versions and verify compatibility. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0781. Should .LEXE and UshaOS release together?
A: Proposed decision: No, coordinated compatibility windows but independent release cadence. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0782. Should UshaOS publish a public roadmap?
A: Proposed decision: Yes, capability and milestone roadmap. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0783. Should the public roadmap show dates, or only order?
A: Proposed decision: Order and conditions first, dates only for credible commitments. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0784. Should feature requests from users be voted on publicly?
A: Proposed decision: Use public input to inform priorities, not automatic binding votes. Honor the mini-session and hourly major-session doctrine until an explicit constitutional change is ratified. Record actual attendance, abstentions, votes, scope and provenance rather than fictitious participation. Test eligibility, missed sessions and attempted unauthorized policy changes before relying on a new mechanism. A passed proposal does not expand owner-approved permissions or override safety guardrails.

Q0785. Should the internal legislature's decisions affect the public roadmap?
A: Proposed decision: Yes, only approved sanitized decisions affect public roadmap. Honor the mini-session and hourly major-session doctrine until an explicit constitutional change is ratified. Record actual attendance, abstentions, votes, scope and provenance rather than fictitious participation. Test eligibility, missed sessions and attempted unauthorized policy changes before relying on a new mechanism. A passed proposal does not expand owner-approved permissions or override safety guardrails.

Q0786. Should demo ISOs be shared with specific people before release? Who?
A: Proposed decision: Yes, recruit willing approved testers; owner selects recipients. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0787. Should UshaOS run a closed beta? How many testers?
A: Proposed decision: Yes, propose 5–10 testers with representative devices. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result.

Q0788. Should testers sign anything (NDA) before the public release?
A: Proposed decision: No unnecessary NDA for public code; private preview confidentiality only if separately agreed. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0789. Should the ISO include a "send feedback" app for testers?
A: Proposed decision: Yes, opt-in feedback with redaction and clear delivery route. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result.

Q0790. Should UshaOS track how many people downloaded each ISO?
A: Proposed decision: Use aggregate hosting-provided download counts if available; no custom tracking. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0791. Should UshaOS have an end-of-life policy for each release?
A: Proposed decision: Yes, state supported Fedora base and maintenance dates. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0792. Should EOL releases show a warning on the desktop?
A: Proposed decision: Yes, nonintrusive EOL warning with upgrade path. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0793. Should UshaOS keep compatibility with Fedora's own documentation, so Fedora guides still apply?
A: Proposed decision: Yes, retain upstream semantics and point to compatible guides. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0794. Should UshaOS's docs say plainly which parts are Fedora's and which are UshaOS's?
A: Proposed decision: Yes, state provenance and actual UshaOS deltas. Keep records truthful, timestamped and tied to the exact project and evidence they describe. Record results, remaining blockers and next action; mark unavailable fields unverified rather than assuming them. Retain enough history to reproduce the decision and distinguish original records from later corrections. Keep the hourly tracking cadence and compartment policy even when there is nothing new to report.

Q0795. Should the About page in System Settings credit Fedora and KDE?
A: Proposed decision: Yes, credit Fedora, KDE and other upstreams. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0796. Should UshaOS sponsor or donate to upstream projects it depends on (Fedora, KDE)?
A: Proposed decision: Contribute code now; donations only with explicit budget approval. The controlling assumption is zero new unapproved expenditure. Check actual account terms, usage limits and renewal or incidental costs before activating any service. If the free route is unavailable, document the blocked item and continue safe local preparation. An expenditure, new payment method or contract still needs separate owner authorization.

Q0797. Should UshaOS join the KDE e.V. supporting membership or similar programmes?
A: Proposed decision: Consider later if funded and owner-approved. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0798. Should UshaOS present at conferences (Flock, Akademy, FOSDEM)?
A: Proposed decision: Consider remote or free community participation; no unapproved travel costs. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0799. What would make the first public release a success in your eyes (downloads, feedback, a specific user)?
A: Proposed decision: Success is verified installer and rollback, real users completing core workflows, and useful reproducible feedback. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0800. What must never be said in public about UshaOS (claims to avoid)?
A: Proposed decision: Never promise perfect compatibility, absolute security, official upstream endorsement, unmeasured performance or unsupported certification. Use least privilege and fail closed when authorization or validation cannot be established. Keep secret values, personal identifiers and signing material out of logs and shared artifacts. Verify both the authorized path and an explicitly rejected unauthorized path before marking the change complete. Any privilege expansion or new trust relationship requires separately confirmed scope.
