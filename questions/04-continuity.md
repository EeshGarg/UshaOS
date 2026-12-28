# 04. Usha Continuity (Q0301–Q0400)

Q0301. Should Usha Continuity be KDE Connect with UshaOS configuration, or a UshaOS app built on KDE Connect's protocol?
A: Proposed decision: Start with KDE Connect configuration, then add UshaOS management UI. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0302. Should UshaOS publish its own Android app, or tell users to install KDE Connect from Google Play or F-Droid?
A: Proposed decision: Use upstream KDE Connect first. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0303. If UshaOS publishes an Android app, should it be a KDE Connect fork, a plugin, or a new app?
A: Proposed decision: Prefer upstream plugin/extensions over a fork or unrelated new app. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0304. Should UshaOS publish an iOS app, knowing Apple restricts background activity, clipboard access and calls?
A: Proposed decision: Evaluate iOS through supported APIs; publish only proven functionality. Collect or expose only what the described capability genuinely needs, with private behavior as the default. Make consent, scope, retention and revocation visible and separate from unrelated features. Test denied or expired permission and disabled collection as well as the normal workflow. Do not upload identifying data or widen permissions merely to make a test pass.

Q0305. Which phone platform matters most to you: Android, iPhone, or both equally?
A: Proposed decision: Android first; iOS later with honest feature limits. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0306. Which Android phone(s) will be used for testing?
A: Proposed decision: Galaxy S24 Ultra is a known candidate; use it only with owner availability and permission. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result.

Q0307. Will an iPhone be available for testing?
A: Proposed decision: Availability unknown; request an iPhone tester before promising support. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result.

Q0308. Should Continuity work with Windows PCs (KDE Connect has a Windows build)?
A: Proposed decision: Yes, optional cross-platform KDE Connect interoperability. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0309. Should Continuity work with Macs (KDE Connect has a macOS build)?
A: Proposed decision: Yes, test upstream-supported features without promising parity. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result.

Q0310. Should Continuity work with other Linux desktops (GNOME via GSConnect)?
A: Proposed decision: Yes, test interoperability with GSConnect. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0311. Should pairing happen at first run of UshaOS, or later from Setup?
A: Proposed decision: Offer at first run, skip or configure anytime. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0312. Should pairing use a QR code shown on screen?
A: Proposed decision: Yes if securely authenticated and verified on both devices. Use least privilege and fail closed when authorization or validation cannot be established. Keep secret values, personal identifiers and signing material out of logs and shared artifacts. Verify both the authorized path and an explicitly rejected unauthorized path before marking the change complete. Any privilege expansion or new trust relationship requires separately confirmed scope.

Q0313. Should universal clipboard be on by default after pairing?
A: Proposed decision: Off by default; explicit clipboard permission. Collect or expose only what the described capability genuinely needs, with private behavior as the default. Make consent, scope, retention and revocation visible and separate from unrelated features. Test denied or expired permission and disabled collection as well as the normal workflow. Do not upload identifying data or widen permissions merely to make a test pass.

Q0314. Should clipboard sync include images and files, or text only?
A: Proposed decision: Text first; files and images via separate sharing permission. Collect or expose only what the described capability genuinely needs, with private behavior as the default. Make consent, scope, retention and revocation visible and separate from unrelated features. Test denied or expired permission and disabled collection as well as the normal workflow. Do not upload identifying data or widen permissions merely to make a test pass.

Q0315. Should clipboard sync have a time limit (for example clear after 2 minutes) for privacy?
A: Proposed decision: Yes, short local history retention configurable, default 2 minutes for sensitive transfers. Collect or expose only what the described capability genuinely needs, with private behavior as the default. Make consent, scope, retention and revocation visible and separate from unrelated features. Test denied or expired permission and disabled collection as well as the normal workflow. Do not upload identifying data or widen permissions merely to make a test pass.

Q0316. Should passwords copied from a password manager be excluded from clipboard sync?
A: Proposed decision: Yes where source metadata supports it; never promise perfect detection. Use least privilege and fail closed when authorization or validation cannot be established. Keep secret values, personal identifiers and signing material out of logs and shared artifacts. Verify both the authorized path and an explicitly rejected unauthorized path before marking the change complete. Any privilege expansion or new trust relationship requires separately confirmed scope.

Q0317. Should nearby file sharing be KDE Connect's share, LocalSend, or both?
A: Proposed decision: Both, KDE Connect paired sharing and optional LocalSend. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0318. Should LocalSend be pre-installed for sharing with devices that don't have KDE Connect?
A: Proposed decision: Offer LocalSend as an optional first-run capability. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0319. Should received files go to Downloads, or ask each time?
A: Proposed decision: Downloads with filename collision handling and choice of destination. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0320. Should notification sync show phone notifications on the PC by default?
A: Proposed decision: Off by default; select apps and visibility. Collect or expose only what the described capability genuinely needs, with private behavior as the default. Make consent, scope, retention and revocation visible and separate from unrelated features. Test denied or expired permission and disabled collection as well as the normal workflow. Do not upload identifying data or widen permissions merely to make a test pass.

Q0321. Should replying to messages (SMS, chat apps) from the PC be enabled?
A: Proposed decision: Opt-in, only supported providers and APIs. Collect or expose only what the described capability genuinely needs, with private behavior as the default. Make consent, scope, retention and revocation visible and separate from unrelated features. Test denied or expired permission and disabled collection as well as the normal workflow. Do not upload identifying data or widen permissions merely to make a test pass.

Q0322. Should SMS history be stored on the PC?
A: Proposed decision: No persistent SMS history by default. Collect or expose only what the described capability genuinely needs, with private behavior as the default. Make consent, scope, retention and revocation visible and separate from unrelated features. Test denied or expired permission and disabled collection as well as the normal workflow. Do not upload identifying data or widen permissions merely to make a test pass.

Q0323. Should phone calls be answerable from the PC where Android allows (audio routing)?
A: Proposed decision: Research supported Android call routing; require device tests. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0324. Should the PC pause media when a call comes in (KDE Connect supports this)?
A: Proposed decision: Yes, optional automatic media pause. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0325. Should application handoff (continue on PC what you did on phone) be pursued, knowing it needs per-app support?
A: Proposed decision: Yes, start with explicit links and files rather than hidden state capture. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0326. Which apps matter most for handoff: browser tabs, documents, maps, video?
A: Proposed decision: Browser tabs and documents first, maps and media later. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0327. Should browser session sharing rely on Firefox Sync, Brave Sync, or a UshaOS mechanism?
A: Proposed decision: Provider sync optional; explicit local transfer as default. Use an authorized configured interface and bounded scope, with no assumption that a particular account or model is currently available. Keep sensitive files and credentials local unless the user explicitly selects and authorizes a transfer. Measure on representative synthetic or permitted inputs and distinguish model suggestions from verified results. Do not automatically execute generated actions, acquire paid usage or claim provider approval.

Q0328. Should "send this tab to my phone" be a desktop shortcut?
A: Proposed decision: Yes, configurable shortcut. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0329. Should document continuation use Nextcloud, Syncthing, or KDE Connect transfers?
A: Proposed decision: Use KDE Connect transfers first, optional Syncthing or Nextcloud for folders. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0330. Should phone filesystem access (browse the phone's storage) be in Dolphin by default?
A: Proposed decision: Yes after per-device storage-access consent. Use a measured baseline and post-change results on comparable hardware rather than an unverified performance promise. Bound concurrency, memory, storage and thermal impact so foreground user work remains responsive. Measure the intended workload plus a representative stressed workload and record failures and variance. Treat the target as an engineering budget subject to evidence, not permission to override device safeguards.

Q0331. Should the phone camera work as a PC webcam (for example via DroidCam-like tools or scrcpy's camera mode)?
A: Proposed decision: Yes, research scrcpy camera support where device permits. Collect or expose only what the described capability genuinely needs, with private behavior as the default. Make consent, scope, retention and revocation visible and separate from unrelated features. Test denied or expired permission and disabled collection as well as the normal workflow. Do not upload identifying data or widen permissions merely to make a test pass.

Q0332. Should the PC use a tablet or phone as a second display (Deskreen, wayvnc, virtual outputs)?
A: Proposed decision: Yes, experimental second-display capability with latency and security tests. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result.

Q0333. Should Android screen mirroring use scrcpy?
A: Proposed decision: Yes for supported Android devices. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0334. If scrcpy, should it be pre-installed and launched from the Continuity app?
A: Proposed decision: Optional scrcpy installed through Continuity Setup. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0335. Should scrcpy over USB be enabled with one click, given it needs Android developer options?
A: Proposed decision: Guide user through developer options and authorized USB debugging; no automatic enablement. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0336. Should wireless screen mirroring be offered, given it needs ADB over Wi-Fi?
A: Proposed decision: Opt-in paired ADB over Wi-Fi only when supported; guide disabling after use. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0337. Should remote control of the PC from the phone (mouse, keyboard, presentation) be on by default?
A: Proposed decision: No, explicit per-device input permission. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0338. Should shared keyboard and mouse across PCs use Input Leap?
A: Proposed decision: Evaluate Input Leap for opt-in shared input. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0339. Should Input Leap be pre-installed, or opt-in?
A: Proposed decision: Opt-in, no always-listening services. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0340. Should shared peripherals (USB over network) be investigated, given the security risks?
A: Proposed decision: Research only; isolate and authenticate USB forwarding. Use least privilege and fail closed when authorization or validation cannot be established. Keep secret values, personal identifiers and signing material out of logs and shared artifacts. Verify both the authorized path and an explicitly rejected unauthorized path before marking the change complete. Any privilege expansion or new trust relationship requires separately confirmed scope.

Q0341. Should folder synchronisation use Syncthing?
A: Proposed decision: Yes, optional Syncthing for selected directories. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0342. Should Syncthing be pre-installed and configured, or opt-in?
A: Proposed decision: Opt-in, per-folder approvals and conflict handling. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0343. Should battery levels of the phone and paired devices show in the taskbar?
A: Proposed decision: Yes, optional compact device status. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0344. Should the PC connect to the phone's hotspot automatically when Wi-Fi is lost (where supported)?
A: Proposed decision: Ask before connecting and transferring on potentially metered data. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0345. Should device discovery work only on the same network, or also over the internet?
A: Proposed decision: Same trusted network by default. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0346. If over the internet, should it use a relay server? Who would run it?
A: Proposed decision: No mandatory relay; evaluate user-managed authenticated connectivity. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0347. Should UshaOS run any server for Continuity, or must it be fully peer-to-peer?
A: Proposed decision: Peer-to-peer baseline, optional self-hosted service only. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0348. Should Tailscale or another mesh VPN be supported for remote Continuity?
A: Proposed decision: Allow user-permitted mesh VPN; no dependency on a commercial service tier. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0349. Should a self-hosted mesh (Headscale, Nebula) be preferred over Tailscale's service?
A: Proposed decision: Prefer self-hostable or standard WireGuard setups when validated. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0350. Should media sync (photos from phone to PC) be automatic?
A: Proposed decision: No, explicit opt-in folder rules and destination. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0351. Should photos sync to a specific folder (Pictures/Phone)?
A: Proposed decision: Yes, default user-configurable Pictures/Phone folder. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0352. Should workspace and app-state sync (open apps, window layout) between PCs be pursued?
A: Proposed decision: Research optional workspace metadata; avoid unconsented content sync. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0353. Should there be one "Devices" app showing every paired device with its capabilities?
A: Proposed decision: Yes, one paired-device view with permissions and status. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0354. Should that Devices app merge with Devices and Drivers, or stay separate?
A: Proposed decision: Separate logical Continuity tab under Control Center. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0355. Should Continuity require each feature to be approved separately (per-permission), or one approval per device?
A: Proposed decision: Per-capability approval, revocable individually. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0356. Should paired devices be removable from both sides?
A: Proposed decision: Yes, revoke credentials and permissions on either side. Use least privilege and fail closed when authorization or validation cannot be established. Keep secret values, personal identifiers and signing material out of logs and shared artifacts. Verify both the authorized path and an explicitly rejected unauthorized path before marking the change complete. Any privilege expansion or new trust relationship requires separately confirmed scope.

Q0357. Should pairing expire after a period of no use?
A: Proposed decision: Prompt to review inactive devices after 90 days; support immediate revocation. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0358. Should Continuity traffic be encrypted end to end (KDE Connect uses TLS between devices)?
A: Proposed decision: Yes, authenticated encrypted connections. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0359. Should UshaOS audit KDE Connect's security before shipping it on by default?
A: Proposed decision: Yes, review upstream security posture and attack surface. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0360. Should Continuity be disabled on public networks automatically?
A: Proposed decision: Yes, default suspend on untrusted/public networks. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0361. Should Continuity work in the live ISO session?
A: Proposed decision: Off by default in live session; temporary pairing only after explicit consent. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0362. Should Waydroid (Android apps on the PC) be part of Continuity, or of app compatibility?
A: Proposed decision: App compatibility, with Continuity links where useful. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0363. Should Android apps from the phone be runnable on the PC (via scrcpy app streaming)?
A: Proposed decision: Yes via explicit scrcpy launch, subject to actual Android support. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0364. Should iMessage or FaceTime integration be investigated, knowing Apple restricts them?
A: Proposed decision: Research supported interfaces only; no unsupported bypasses. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0365. Should "Find my phone" (ring the phone from the PC) be visible by default?
A: Proposed decision: Yes, opt-in after pairing. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0366. Should "Find my PC" (locate or ring the PC from the phone) be offered?
A: Proposed decision: Yes, ring device first; location only explicit permission. Collect or expose only what the described capability genuinely needs, with private behavior as the default. Make consent, scope, retention and revocation visible and separate from unrelated features. Test denied or expired permission and disabled collection as well as the normal workflow. Do not upload identifying data or widen permissions merely to make a test pass.

Q0367. Should the PC unlock when the paired phone is near (proximity unlock)?
A: Proposed decision: No automatic proximity unlock default. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0368. If proximity unlock, is that acceptable for security, or only as a second factor?
A: Proposed decision: At most an additional verified factor; never sole factor. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0369. Should the phone be usable as a security key for login (FIDO over Bluetooth)?
A: Proposed decision: Research standards-based FIDO support; no custom authentication shortcuts. Use least privilege and fail closed when authorization or validation cannot be established. Keep secret values, personal identifiers and signing material out of logs and shared artifacts. Verify both the authorized path and an explicitly rejected unauthorized path before marking the change complete. Any privilege expansion or new trust relationship requires separately confirmed scope.

Q0370. Should Continuity work between two UshaOS PCs with no phone involved?
A: Proposed decision: Yes, same peer-to-peer permission model. Use an authorized configured interface and bounded scope, with no assumption that a particular account or model is currently available. Keep sensitive files and credentials local unless the user explicitly selects and authorizes a transfer. Measure on representative synthetic or permitted inputs and distinguish model suggestions from verified results. Do not automatically execute generated actions, acquire paid usage or claim provider approval.

Q0371. Should Continuity sync Wi-Fi passwords between PCs?
A: Proposed decision: No default password sync; use explicit secure export where supported. Use least privilege and fail closed when authorization or validation cannot be established. Keep secret values, personal identifiers and signing material out of logs and shared artifacts. Verify both the authorized path and an explicitly rejected unauthorized path before marking the change complete. Any privilege expansion or new trust relationship requires separately confirmed scope.

Q0372. Should Continuity sync bookmarks and passwords between PCs (browser-independent)?
A: Proposed decision: Bookmarks opt-in; passwords only through dedicated authorized password manager. Use least privilege and fail closed when authorization or validation cannot be established. Keep secret values, personal identifiers and signing material out of logs and shared artifacts. Verify both the authorized path and an explicitly rejected unauthorized path before marking the change complete. Any privilege expansion or new trust relationship requires separately confirmed scope.

Q0373. Should UshaOS contribute Continuity improvements upstream to KDE Connect?
A: Proposed decision: Yes, upstream fixes first. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0374. Should UshaOS ask KDE for collaboration or mentorship on Continuity work?
A: Proposed decision: Yes, respectful collaboration, no assumed commitment. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0375. Should the Continuity brand be shown in the UI ("Usha Continuity"), or keep "KDE Connect"?
A: Proposed decision: Use Usha Continuity branding with clear KDE Connect credit. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior.

Q0376. Is "Usha Continuity" a final name, or a working name?
A: Proposed decision: Working name pending clearance and owner approval. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0377. Should Continuity be available on Minima, Server and Embedded too?
A: Proposed decision: Offer optional headless/limited capabilities where useful. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0378. Should Server use Continuity for notifications (for example "backup finished" on the phone)?
A: Proposed decision: Yes, opt-in alert channel with no sensitive payload by default. Preserve user data and the last known-good state; successful conversion or verification does not authorize erasing a source. For any state-changing operation, produce an affected-item preview and recovery method before execution. Verify by exercising the restore or rollback path, including interruption and partial-failure cases. Stop at a non-destructive staged result if recovery or separate destructive-action approval is missing.

Q0379. Should Continuity integrate with home automation (Home Assistant)?
A: Proposed decision: Optional research through standard Home Assistant APIs. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0380. Should smartwatches be considered (Gadgetbridge integration)?
A: Proposed decision: Research optional Gadgetbridge integration. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0381. Should tablets be first-class devices (iPad and Android tablets)?
A: Proposed decision: Yes, Android tablets first and iPad features according to supported APIs. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0382. Should game controllers paired to the phone be usable on the PC?
A: Proposed decision: Research input forwarding with explicit pairing and low latency tests. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result.

Q0383. Should audio from the PC play on the phone (or the other way round)?
A: Proposed decision: Optional audio streaming, with device approval and clear routing. Prefer local-only or explicitly scoped authenticated access; avoid unexpected listeners and public exposure. Document data flow, trusted endpoints and service dependencies, including how the user disables the feature. Test legitimate connection, denied connection and recovery after loss of connectivity. Any broader exposure or new external service requires a separate security and scope review.

Q0384. Should the PC use the phone as a microphone?
A: Proposed decision: Optional microphone forwarding with prominent active indicator. Collect or expose only what the described capability genuinely needs, with private behavior as the default. Make consent, scope, retention and revocation visible and separate from unrelated features. Test denied or expired permission and disabled collection as well as the normal workflow. Do not upload identifying data or widen permissions merely to make a test pass.

Q0385. Should Continuity have its own test lab (phones in CI), or be tested by hand?
A: Proposed decision: Start manual real-device tests and automated protocol tests; dedicated lab later. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result.

Q0386. If by hand, how often will you test on your own devices?
A: Proposed decision: Propose testing before release and after relevant changes; owner availability must be confirmed. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result.

Q0387. Should Continuity features be marked "experimental" in the UI until tested on several phones?
A: Proposed decision: Yes, label unverified features honestly. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result.

Q0388. Which Continuity feature should ship first?
A: Proposed decision: Reliable pairing and user-initiated file sharing. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0389. Which three Continuity features matter most to you?
A: Proposed decision: Secure file sharing, clipboard opt-in and phone-to-PC handoff. Collect or expose only what the described capability genuinely needs, with private behavior as the default. Make consent, scope, retention and revocation visible and separate from unrelated features. Test denied or expired permission and disabled collection as well as the normal workflow. Do not upload identifying data or widen permissions merely to make a test pass.

Q0390. Should Continuity work without Google Play Services on the phone (for example GrapheneOS, LineageOS)?
A: Proposed decision: Yes, avoid mandatory Google Play Services for core features. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0391. Should a phone's notifications be mirrored to every paired PC, or only the active one?
A: Proposed decision: Only selected active PC by default. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0392. Should Continuity respect the PC's Do Not Disturb mode?
A: Proposed decision: Yes, honor Do Not Disturb. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0393. Should Continuity log events for troubleshooting, and for how long?
A: Proposed decision: Bounded redacted local logs, default 7 days. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0394. Should Continuity send any data to UshaOS (crash reports), with consent?
A: Proposed decision: No automatic uploads; optional redacted report preview. Collect or expose only what the described capability genuinely needs, with private behavior as the default. Make consent, scope, retention and revocation visible and separate from unrelated features. Test denied or expired permission and disabled collection as well as the normal workflow. Do not upload identifying data or widen permissions merely to make a test pass.

Q0395. Should Continuity work across different user accounts on the same PC?
A: Proposed decision: Isolate by OS user account. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0396. Should a family plan exist (a parent's phone paired to a child's PC with limits)?
A: Proposed decision: Defer family-specific features until a clear consent and permissions design exists. Make this a scoped deliverable or research item rather than an unlimited expansion of the product. Prefer maintainable components, keep dependencies explicit and document what is out of scope. Define the representative workflow and acceptance evidence before implementation or adoption. If work is blocked or unproven, continue the approved backlog and report the precise dependency.

Q0397. Should parental controls be part of UshaOS at all?
A: Proposed decision: Offer optional device-local parental controls with transparent settings. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.

Q0398. Should Continuity have a public protocol document, so other apps can integrate?
A: Proposed decision: Yes, document supported upstream protocol and Usha extensions. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist.

Q0399. Should Continuity be marketed against Apple Continuity directly, or described on its own terms?
A: Proposed decision: Describe it on its own merits, use factual comparisons only. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict.

Q0400. What would make you say Usha Continuity "works" for you personally?
A: Proposed decision: Reliable pairing, file sharing and handoff on actual devices without manual terminal steps or cloud dependency. Preserve a supported baseline and distinguish experimentally plausible support from a verified user workflow. Use the existing upstream-compatible interface or maintained backend before creating a permanent fork. Test installation, operation, failure behavior and removal or recovery on the applicable platform. Publish a versioned compatibility result with relevant hardware or software versions and mark untested cases.
