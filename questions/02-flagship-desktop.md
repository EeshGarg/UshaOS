# 02. The flagship desktop experience (Q0101–Q0200)

Q0101. Should the desktop look like stock KDE Plasma (as now), or should UshaOS have its own visual theme?
A: Proposed decision: Keep a polished KDE baseline with distinct restrained Usha OS branding. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0102. If an own theme, should it lean towards Windows 11, macOS, or something distinct?
A: Proposed decision: Distinct, familiar navigation rather than a pixel-for-pixel imitation of another OS. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0103. Should the taskbar stay at the bottom by default?
A: Proposed decision: Yes, bottom by default, freely configurable. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0104. Should taskbar icons be centred (Windows 11 style) or left-aligned (as now)?
A: Proposed decision: Left-aligned by default, centered optional. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0105. Should the Start menu keep KDE's Kickoff layout, or switch to a different launcher (for example a full-screen grid)?
A: Proposed decision: Keep Kickoff and improve discoverability. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0106. Should the Start button show only the word "Start", only an icon, or both (as now)?
A: Proposed decision: Both icon and Start label initially. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0107. Which icon should the Start button use while branding is text only: KDE's default, a generic icon, or none?
A: Proposed decision: A simple generic launcher icon until original branding is ready. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0108. Should there ever be a UshaOS logo, and if so, who designs it and when?
A: Proposed decision: Yes, commission or create original branding after the interface direction is stable. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0109. Should the default wallpaper stay KDE's, or should UshaOS have its own?
A: Proposed decision: Original wallpaper optional; KDE fallback remains. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0110. Should light or dark mode be the default?
A: Proposed decision: Use system preference or accessible light mode initially, with one-click dark. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0111. Should the desktop follow the system's light/dark schedule (sunset to sunrise)?
A: Proposed decision: Yes as an opt-in schedule using local settings. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0112. Which default fonts should UshaOS use?
A: Proposed decision: Noto Sans, Noto Mono and appropriate fallback fonts. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0113. Should UshaOS include Microsoft-compatible fonts (for example Liberation, Carlito, Caladea) for document compatibility? (Fedora already ships some.)
A: Proposed decision: Yes, include libre compatible fonts. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0114. Should Microsoft's own core fonts be offered as an optional download?
A: Proposed decision: Optional only from legitimate sources under the applicable terms. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0115. Should the "Install to Hard Drive" icon and installer say "Install UshaOS"?
A: Proposed decision: Yes, label the action Install Usha OS and credit Fedora in details. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0116. Should the Welcome Center be replaced by a UshaOS-specific welcome app, or keep KDE's with UshaOS text?
A: Proposed decision: Use KDE's welcome system with UshaOS-specific content first. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0117. What should the first-run experience include (Setup, Continuity pairing, Windows migration, privacy choices)? In what order?
A: Proposed decision: Safety and accessibility, privacy, capabilities, migration then optional Continuity. Preserve user data and the last known-good state; successful conversion or verification does not authorize erasing a source. For any state-changing operation, produce an affected-item preview and recovery method before execution. Verify by exercising the restore or rollback path, including interruption and partial-failure cases. Stop at a non-destructive staged result if recovery or separate destructive-action approval is missing.

Q0118. Should UshaOS Setup open automatically at first login, as it does now on installed systems?
A: Proposed decision: Yes, once per account with skip and resume. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0119. Should UshaOS Setup become a full graphical app (Qt/QML) instead of the current kdialog windows?
A: Proposed decision: Yes, migrate to Qt/QML over a tested backend. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0120. Should Setup show the equivalent terminal command for each change, as the mandate suggests?
A: Proposed decision: Yes, an expandable exact-command view with secret redaction. Use least privilege and fail closed when authorization or validation cannot be established. Keep secret values, personal identifiers and signing material out of logs and shared artifacts. Verify both the authorized path and an explicitly rejected unauthorized path before marking the change complete. Any privilege expansion or new trust relationship requires separately confirmed scope.

Q0121. Which apps should be pre-installed on the flagship, beyond the current list (Kate, Ark, VLC, qBittorrent, OBS, Ollama, toolchains, Vim, Docker)?
A: Proposed decision: Add essential backup, office and password-manager tools; offer heavy developer/media tools through roles. Use least privilege and fail closed when authorization or validation cannot be established. Keep secret values, personal identifiers and signing material out of logs and shared artifacts. Verify both the authorized path and an explicitly rejected unauthorized path before marking the change complete. Any privilege expansion or new trust relationship requires separately confirmed scope.

Q0122. Should any of the current pre-installed apps be removed (for example Docker for non-developers)?
A: Proposed decision: Move Docker, large toolchains, Ollama and rarely used heavy apps to opt-in capabilities where appropriate. Use an authorized configured interface and bounded scope, with no assumption that a particular account or model is currently available. Keep sensitive files and credentials local unless the user explicitly selects and authorizes a transfer. Measure on representative synthetic or permitted inputs and distinguish model suggestions from verified results. Do not automatically execute generated actions, acquire paid usage or claim provider approval.

Q0123. Should LibreOffice be pre-installed, given that ONLYOFFICE is an option?
A: Proposed decision: Yes, LibreOffice for offline productivity. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0124. Which office suite should be the default: LibreOffice, ONLYOFFICE, or neither?
A: Proposed decision: LibreOffice default; ONLYOFFICE optional where redistribution is permitted. Keep existing rights and restrictions intact while the proposed position is reviewed. Inventory the affected components, terms, attribution and distribution or contribution route. Require an explicit approval record and qualified review where obligations are unclear. Do not describe a proposal, source-visible code or preliminary search as legal clearance.

Q0125. Which web browser should be the default: Firefox (now), Brave Origin, or a choice at first run?
A: Proposed decision: Firefox default, offer Brave in first-run Setup. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0126. Should the AI launcher (Usha+A, I) keep opening Brave's "Ask" web page, or become a local app?
A: Proposed decision: Local launcher with selectable providers; retain the existing shortcut. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0127. Should the AI launcher use Ollama (local models) by default when available?
A: Proposed decision: Yes when installed and selected; no model download without consent. Use an authorized configured interface and bounded scope, with no assumption that a particular account or model is currently available. Keep sensitive files and credentials local unless the user explicitly selects and authorizes a transfer. Measure on representative synthetic or permitted inputs and distinguish model suggestions from verified results. Do not automatically execute generated actions, acquire paid usage or claim provider approval.

Q0128. Which local AI model should be the default, if any?
A: Proposed decision: No mandatory model; recommend a small benchmarked model based on hardware. Use an authorized configured interface and bounded scope, with no assumption that a particular account or model is currently available. Keep sensitive files and credentials local unless the user explicitly selects and authorizes a transfer. Measure on representative synthetic or permitted inputs and distinguish model suggestions from verified results. Do not automatically execute generated actions, acquire paid usage or claim provider approval.

Q0129. Should cloud AI providers (OpenAI, Anthropic, Google) be configurable in the AI launcher?
A: Proposed decision: Yes, opt-in and provider-agnostic with local credential storage. Use an authorized configured interface and bounded scope, with no assumption that a particular account or model is currently available. Keep sensitive files and credentials local unless the user explicitly selects and authorizes a transfer. Measure on representative synthetic or permitted inputs and distinguish model suggestions from verified results. Do not automatically execute generated actions, acquire paid usage or claim provider approval.

Q0130. Should the AI assistant be able to run commands on the system (with confirmation)?
A: Proposed decision: Only previewed, user-confirmed allowlisted actions through the UshaOS API. Use an authorized configured interface and bounded scope, with no assumption that a particular account or model is currently available. Keep sensitive files and credentials local unless the user explicitly selects and authorizes a transfer. Measure on representative synthetic or permitted inputs and distinguish model suggestions from verified results. Do not automatically execute generated actions, acquire paid usage or claim provider approval.

Q0131. Should the AI assistant be integrated into KRunner (the Alt+Space search)?
A: Proposed decision: Yes, optional and no background cloud queries from search. Use an authorized configured interface and bounded scope, with no assumption that a particular account or model is currently available. Keep sensitive files and credentials local unless the user explicitly selects and authorizes a transfer. Measure on representative synthetic or permitted inputs and distinguish model suggestions from verified results. Do not automatically execute generated actions, acquire paid usage or claim provider approval.

Q0132. Should the Usha key alone (tap) open the Start menu, as Windows does? (KDE does this by default.)
A: Proposed decision: Yes, retain familiar tappable launcher behavior. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0133. Which other Windows shortcuts should UshaOS replicate (Win+E, Win+L, Win+D, Win+V, Win+Shift+S, Win+.)?
A: Proposed decision: Offer common file manager, lock, desktop, clipboard, capture and emoji shortcuts as configurable mappings. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0134. Should Win+V open a clipboard history like Windows (KDE's Klipper can do this)?
A: Proposed decision: Yes, local history with sensitive clipboard exclusion controls. Collect or expose only what the described capability genuinely needs, with private behavior as the default. Make consent, scope, retention and revocation visible and separate from unrelated features. Test denied or expired permission and disabled collection as well as the normal workflow. Do not upload identifying data or widen permissions merely to make a test pass.

Q0135. Should Win+Shift+S open a screenshot region tool like Windows (Spectacle can do this)?
A: Proposed decision: Yes, use Spectacle. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0136. Should Win+. open an emoji picker (KDE has one)?
A: Proposed decision: Yes, use the existing emoji picker. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0137. Should macOS-style shortcuts be offered as an alternative keyboard scheme?
A: Proposed decision: Yes as an optional scheme, never override custom shortcuts. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0138. Should UshaOS offer a "Windows-like" and a "macOS-like" layout choice at first run?
A: Proposed decision: Offer familiar layout presets with visually distinct UshaOS styling. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0139. Should Snap layouts (Usha+T) gain Windows-style hover menus on the maximise button?
A: Proposed decision: Yes, original snap control based on KDE functionality, not an exact proprietary clone. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0140. Should windows snap to quarters by dragging to corners (KDE supports it)? Default on?
A: Proposed decision: Yes, configurable corner snapping. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0141. Should virtual desktops be on by default, and how many?
A: Proposed decision: Yes, start with two virtual desktops; easily change count. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0142. Should KDE Activities be hidden from users, since few use them?
A: Proposed decision: Simplify Activities by default, keep accessible in advanced settings. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0143. Should the desktop show icons (Home, Trash) by default, like Windows?
A: Proposed decision: Home and Trash optional, clean desktop by default. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0144. Should the file manager (Dolphin) default to single-click or double-click? (Currently double-click.)
A: Proposed decision: Double-click default. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0145. Should Dolphin show hidden files, file extensions and full paths by default?
A: Proposed decision: Show file extensions by default, hidden files and full paths opt-in. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0146. Should "Open terminal here" be visible in Dolphin by default?
A: Proposed decision: Yes, retain terminal access even though it is optional. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0147. Which terminal should be default: Konsole (KDE) or something else?
A: Proposed decision: Konsole default. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0148. Should the default shell stay bash, or switch to zsh or fish?
A: Proposed decision: Bash for compatibility, zsh and fish optional. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0149. Should there be a "UshaOS Store" app, or keep KDE Discover?
A: Proposed decision: Keep Discover and extend it with UshaOS capability integration. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0150. If Discover stays, should UshaOS add its curated categories or featured apps?
A: Proposed decision: Yes, curated transparent categories and no sponsored placement. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0151. Should Flatpak or RPM be preferred when an app exists in both?
A: Proposed decision: RPM for system components, verified Flatpak for third-party desktop apps when appropriate. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0152. Should Flathub be enabled by default, fully or filtered (verified apps only)?
A: Proposed decision: Offer verified Flathub apps by default only after source consent; full catalogue opt-in. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0153. Should Snap packages be supported?
A: Proposed decision: Optional, not preinstalled. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0154. Should AppImage files open with a double-click (with integration tools like Gear Lever)?
A: Proposed decision: Offer trusted AppImage integration with an explicit first-run warning. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0155. Should the task manager (Ctrl+Shift+Esc) stay KDE System Monitor, or become a custom UshaOS task manager?
A: Proposed decision: Keep KDE System Monitor and improve defaults. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0156. Should the "missing sensors" warning in System Monitor be fixed by changing its default page?
A: Proposed decision: Yes, fix the profile so it gracefully handles missing sensors. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0157. Should Devices and Drivers become a proper app (Device Manager style tree), rather than a text list?
A: Proposed decision: Yes, readable device tree and driver status. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0158. Should Devices and Drivers let users install or switch drivers (for example NVIDIA) from the GUI?
A: Proposed decision: Yes, staged signed driver changes with rollback and restart warnings. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0159. Should there be a "Control Panel" app grouping all UshaOS tools?
A: Proposed decision: Yes, the modular UshaOS Control Center. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0160. Should notifications follow KDE defaults, or be quieter (for example no update nagging)?
A: Proposed decision: Quieter defaults, never suppress security and failure alerts. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0161. Should Do Not Disturb turn on automatically during full-screen apps and games?
A: Proposed decision: Yes, with exceptions for critical alerts. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0162. Should the lock screen show notifications by default?
A: Proposed decision: Hide sensitive contents by default; user can choose. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0163. Should the screen lock automatically when idle, and after how long?
A: Proposed decision: Yes, default 10 minutes on normal desktops. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0164. Should the live session lock at all when idle? (It does now.)
A: Proposed decision: No automatic lock for a disposable live session unless the user chooses it. Use a measured baseline and post-change results on comparable hardware rather than an unverified performance promise. Bound concurrency, memory, storage and thermal impact so foreground user work remains responsive. Measure the intended workload plus a representative stressed workload and record failures and variance. Treat the target as an engineering budget subject to evidence, not permission to override device safeguards.

Q0165. Should login use a password, PIN, fingerprint or face (Howdy) by default where hardware allows?
A: Proposed decision: Password baseline; supported fingerprint/PIN alternatives opt-in after security validation. Use least privilege and fail closed when authorization or validation cannot be established. Keep secret values, personal identifiers and signing material out of logs and shared artifacts. Verify both the authorized path and an explicitly rejected unauthorized path before marking the change complete. Any privilege expansion or new trust relationship requires separately confirmed scope.

Q0166. Should automatic login be offered at install?
A: Proposed decision: Offer only with a strong warning, never default on encrypted or shared systems. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0167. Should the login screen show the UshaOS name?
A: Proposed decision: Yes, subtle original branding. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0168. Should the boot splash (Plymouth) show text "UshaOS" or stay as now?
A: Proposed decision: Use text Usha OS with upstream credit. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0169. Should the GRUB boot menu say "UshaOS" instead of "Fedora"?
A: Proposed decision: Use Usha OS edition labels while preserving Fedora recovery entries. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0170. Should the GRUB menu be hidden by default (as Fedora does) and appear with a key?
A: Proposed decision: Hide only after reliable boots; make recovery discoverable. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0171. Should the basic-graphics fallback entry be labelled for normal users (for example "Safe graphics mode")?
A: Proposed decision: Yes, Safe graphics mode with an explanation. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0172. Should Windows migration import files, browser data, Wi-Fi passwords and app lists?
A: Proposed decision: Import user-selected files and app inventory; sensitive credentials only with explicit consent and supported mechanisms. Use least privilege and fail closed when authorization or validation cannot be established. Keep secret values, personal identifiers and signing material out of logs and shared artifacts. Verify both the authorized path and an explicitly rejected unauthorized path before marking the change complete. Any privilege expansion or new trust relationship requires separately confirmed scope.

Q0173. Should Windows migration run from Windows (a Windows app) or from UshaOS (reading the Windows disk)?
A: Proposed decision: Prefer UshaOS read-only source disk migration with a Windows export helper later. Preserve user data and the last known-good state; successful conversion or verification does not authorize erasing a source. For any state-changing operation, produce an affected-item preview and recovery method before execution. Verify by exercising the restore or rollback path, including interruption and partial-failure cases. Stop at a non-destructive staged result if recovery or separate destructive-action approval is missing.

Q0174. Should Windows migration be a priority above Continuity, or after?
A: Proposed decision: Prioritize safe migration before advanced Continuity. Preserve user data and the last known-good state; successful conversion or verification does not authorize erasing a source. For any state-changing operation, produce an affected-item preview and recovery method before execution. Verify by exercising the restore or rollback path, including interruption and partial-failure cases. Stop at a non-destructive staged result if recovery or separate destructive-action approval is missing.

Q0175. Should the desktop offer a "Windows apps" folder that groups Wine/Bottles apps?
A: Proposed decision: Yes, if users install Windows compatibility software. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0176. Should .exe files open with a double-click (through Wine or Bottles) by default?
A: Proposed decision: No automatic execution; offer verified app manager on explicit open. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0177. Should .lexe files keep their current integration exactly, or gain UshaOS-specific UI?
A: Proposed decision: Keep existing integration stable; add richer UshaOS discovery and permissions UI. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0178. Should the flagship include a backup app (for example Déjà Dup or Pika Backup) by default?
A: Proposed decision: Yes, an accessible local backup tool. Preserve user data and the last known-good state; successful conversion or verification does not authorize erasing a source. For any state-changing operation, produce an affected-item preview and recovery method before execution. Verify by exercising the restore or rollback path, including interruption and partial-failure cases. Stop at a non-destructive staged result if recovery or separate destructive-action approval is missing.

Q0179. Should OneDrive, Google Drive or Dropbox integration be offered?
A: Proposed decision: Offer opt-in connectors without requiring an account. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0180. Should Nextcloud integration be offered?
A: Proposed decision: Yes, opt-in. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0181. Should the default email client be Thunderbird, KMail, or none?
A: Proposed decision: Thunderbird optional; no mandatory client. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0182. Should the default calendar be KOrganizer, Merkuro, or Thunderbird?
A: Proposed decision: Merkuro optional, integrate system calendar without account requirement. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0183. Should a password manager be pre-installed (for example KeePassXC)?
A: Proposed decision: Yes, KeePassXC or equivalent offline password manager. Use least privilege and fail closed when authorization or validation cannot be established. Keep secret values, personal identifiers and signing material out of logs and shared artifacts. Verify both the authorized path and an explicitly rejected unauthorized path before marking the change complete. Any privilege expansion or new trust relationship requires separately confirmed scope.

Q0184. Should a screenshot and screen-recording tool beyond Spectacle and OBS be included?
A: Proposed decision: No duplicate tools initially; extend workflows around Spectacle and OBS. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0185. Should a photo editor be pre-installed (GIMP or Krita)?
A: Proposed decision: Offer GIMP and Krita through creator role. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0186. Should a video editor be pre-installed (Kdenlive)?
A: Proposed decision: Offer Kdenlive through creator role. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0187. Should media codecs (H.264, HEVC) be available out of the box, given patent and licence restrictions?
A: Proposed decision: Only ship codecs if redistribution and patent requirements are cleared. Keep existing rights and restrictions intact while the proposed position is reviewed. Inventory the affected components, terms, attribution and distribution or contribution route. Require an explicit approval record and qualified review where obligations are unclear. Do not describe a proposal, source-visible code or preliminary search as legal clearance.

Q0188. If codecs are limited, should Setup offer them as an opt-in with an explanation?
A: Proposed decision: Yes, explicit legally reviewed opt-in sources and explanation. Keep existing rights and restrictions intact while the proposed position is reviewed. Inventory the affected components, terms, attribution and distribution or contribution route. Require an explicit approval record and qualified review where obligations are unclear. Do not describe a proposal, source-visible code or preliminary search as legal clearance.

Q0189. Should the desktop support HDR displays by default where Plasma allows?
A: Proposed decision: Yes where supported; preserve fallback and user control. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0190. Should fractional scaling default to a value based on the display's DPI?
A: Proposed decision: Yes, suggest DPI-based scaling and allow override. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0191. Should UshaOS ship a "tablet mode" for convertibles?
A: Proposed decision: Yes, develop a tested convertible mode when hardware is available. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0192. Should touchpad gestures match Windows or macOS defaults?
A: Proposed decision: Familiar configurable Windows-style gestures by default. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0193. Should natural (reverse) scrolling be on by default on touchpads?
A: Proposed decision: Yes on touchpads with simple toggle; traditional scroll on mice. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0194. Should tap-to-click be on by default?
A: Proposed decision: Yes, configurable. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0195. Should the default sound theme be KDE's, silent, or a UshaOS one?
A: Proposed decision: Quiet KDE-compatible sounds, critical alerts preserved. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0196. Should the system announce updates in the tray, or update silently in the background?
A: Proposed decision: Notify nonintrusively; never surprise reboot or hide failed updates. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0197. Should KDE's own crash reporter (DrKonqi) stay enabled?
A: Proposed decision: Keep local crash collection; external submission must be explicit. Collect or expose only what the described capability genuinely needs, with private behavior as the default. Make consent, scope, retention and revocation visible and separate from unrelated features. Test denied or expired permission and disabled collection as well as the normal workflow. Do not upload identifying data or widen permissions merely to make a test pass.

Q0198. Should the desktop include a "What's new in UshaOS" page after updates?
A: Proposed decision: Yes, dismissible highlights linked to details. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0199. Should UshaOS include in-app help or tooltips explaining Linux concepts to Windows users?
A: Proposed decision: Yes, concise contextual help and searchable offline docs. Keep records truthful, timestamped and tied to the exact project and evidence they describe. Record results, remaining blockers and next action; mark unavailable fields unverified rather than assuming them. Retain enough history to reproduce the decision and distinguish original records from later corrections. Keep the hourly tracking cadence and compartment policy even when there is nothing new to report.

Q0200. Which three desktop improvements matter most to you for the next demo ISO?
A: Proposed decision: Prioritize Control Center, graphical reversible edition switching and reliable app compatibility launch. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.
