# 07. Security, privacy and recovery (Q0601–Q0700)

Q0601. Should SELinux stay enforcing on every edition, as in Fedora?
A:

Q0602. Should UshaOS add its own SELinux policy for its tools, or rely on Fedora's?
A:

Q0603. Should Secure Boot be required, recommended, or optional on the flagship?
A:

Q0604. Should UshaOS ever ship its own Secure Boot shim signed by Microsoft? (This needs a formal review process and money.)
A:

Q0605. Until then, is relying on Fedora's signed shim, GRUB and kernel acceptable?
A:

Q0606. Should UshaOS support measured boot and TPM-based disk unlocking?
A:

Q0607. Should disk encryption be on by default at install?
A:

Q0608. If encryption is on, should the recovery key be shown, saved to a file, or printed?
A:

Q0609. Should UshaOS offer encrypted home directories (systemd-homed)?
A:

Q0610. Should the firewall block all incoming connections by default on the flagship?
A:

Q0611. Should SSH be installed but disabled by default on the flagship?
A:

Q0612. Should SSH be enabled by default on Server?
A:

Q0613. Should password login over SSH be disabled by default on Server (keys only)?
A:

Q0614. Should automatic security updates be on by default?
A:

Q0615. Should security updates install without a reboot where possible?
A:

Q0616. Should UshaOS publish its own security advisories, or point to Fedora's?
A:

Q0617. Should there be a security contact (an email or form) for vulnerability reports?
A:

Q0618. Who should receive security reports?
A:

Q0619. Should UshaOS have a bug bounty, now or ever?
A:

Q0620. Should UshaOS's own code be audited by an outside party before the first public release?
A:

Q0621. Should UshaOS sign its git commits and tags?
A:

Q0622. Should CI build provenance (SLSA attestations) be published with ISOs?
A:

Q0623. Should the SBOM be published with every ISO?
A:

Q0624. Should the SBOM include vulnerability data (VEX)?
A:

Q0625. Should UshaOS scan its images for known vulnerabilities in CI (for example with Grype or Trivy)?
A:

Q0626. Should a failed vulnerability scan block a release?
A:

Q0627. Should UshaOS collect any telemetry at all?
A:

Q0628. If telemetry exists, should it be opt-in only, with every field documented?
A:

Q0629. Should crash reports go anywhere (Fedora's ABRT goes to Fedora)? Should that stay on?
A:

Q0630. Should UshaOS disable Fedora's "countme" in dnf (anonymous user counting)?
A:

Q0631. Should UshaOS disable KDE's optional usage statistics (they are off by default)?
A:

Q0632. Should the browser be hardened by default (privacy settings, tracker blocking)?
A:

Q0633. Should DNS-over-HTTPS or DNS-over-TLS be on by default?
A:

Q0634. Which DNS provider should be default, if any (system's, Quad9, Cloudflare)?
A:

Q0635. Should MAC address randomisation for Wi-Fi be on by default?
A:

Q0636. Should a VPN client (WireGuard) be pre-installed with a GUI?
A:

Q0637. Should Tor Browser be offered?
A:

Q0638. Should the per-app network sandbox block network for new apps by default (deny-by-default)?
A:

Q0639. Should the per-app network sandbox ask the user when an app first connects (like Little Snitch or OpenSnitch)?
A:

Q0640. Should OpenSnitch be adopted for that, rather than extending ushaos-net?
A:

Q0641. Should camera and microphone use show an indicator and be blockable per app?
A:

Q0642. Should screen sharing require a portal permission every time (Wayland does this)?
A:

Q0643. Should UshaOS include an antivirus (ClamAV) by default?
A:

Q0644. Should UshaOS include a rootkit checker?
A:

Q0645. Should USB devices be blocked until approved (USBGuard) on any edition?
A:

Q0646. Should USBGuard be on for Server or Embedded by default?
A:

Q0647. Should the system lock after failed logins (faillock), and with what limits?
A:

Q0648. Should UshaOS support smart cards and YubiKeys for login?
A:

Q0649. Should sudo require a password every time, or cache it for a few minutes (default)?
A:

Q0650. Should the first user be an administrator by default (as Fedora does)?
A:

Q0651. Should UshaOS create a separate standard (non-admin) account for daily use?
A:

Q0652. Should guest accounts be supported?
A:

Q0653. Should UshaOS support Active Directory or FreeIPA domain joining from the GUI?
A:

Q0654. Should Server support LDAP or SSO for its web UI?
A:

Q0655. Should privileged operations in `ushaos` always go through polkit, never sudo?
A:

Q0656. Should `ushaos` drop privileges when it does not need root (for example `plan`)?
A:

Q0657. Should the journaled transaction files be readable by non-root users?
A:

Q0658. Should transaction journals be signed, so tampering is detectable?
A:

Q0659. Should `ushaos verify` run automatically at boot (as the health check does in tests)?
A:

Q0660. Should `ushaos verify` results be shown in a GUI notification when something unexpected changes?
A:

Q0661. Should restore points (ADR 0011) wait for Fedora's snapm, or should UshaOS ship snapper now?
A:

Q0662. Should restore points be created before every update automatically?
A:

Q0663. How many restore points should be kept?
A:

Q0664. Should the boot menu list restore points so a broken system can boot an older snapshot?
A:

Q0665. Should a broken update roll back automatically if the system fails to boot (greenboot)?
A:

Q0666. Should the recovery environment be on the disk (a recovery partition) or only on the ISO?
A:

Q0667. Should "reset to factory" keep user files by default?
A:

Q0668. Should UshaOS back up user files before any destructive operation?
A:

Q0669. Should the graphics fallback (basic graphics mode) be selected automatically after a failed graphical boot?
A:

Q0670. Should UshaOS detect a GPU driver crash and offer to switch drivers at the next boot?
A:

Q0671. Should the system keep a "last known good" configuration for drivers?
A:

Q0672. Should kernel crashes (kdump) be collected by default?
A:

Q0673. Should logs be kept for a set period (journald retention)? How long?
A:

Q0674. Should logs be shareable with one click for support (with personal data removed)?
A:

Q0675. Should UshaOS run a public status page for its update servers, if any exist?
A:

Q0676. Should Continuity, USHA VM and the network sandbox each get a threat model document?
A:

Q0677. Should UshaOS write a threat model for the whole OS before the first release?
A:

Q0678. Should USHA VM guests be isolated from the host network by default?
A:

Q0679. Should USHA VM support confidential computing (AMD SEV, Intel TDX) on Server?
A:

Q0680. Should .lexe apps keep their own isolation model, or also use UshaOS's sandbox?
A:

Q0681. Should Flatpak apps with broad permissions (full home access) show a warning?
A:

Q0682. Should UshaOS block known-malicious domains system-wide?
A:

Q0683. Should UshaOS support parental controls (Malcontent, time limits, content filters)?
A:

Q0684. Should UshaOS meet any compliance standard (CIS benchmarks, STIG) for Server?
A:

Q0685. Should a hardening profile (CIS level 1) be a capability users can turn on?
A:

Q0686. Should FIPS mode be supported on Server?
A:

Q0687. Should UshaOS's GitHub repository require two-factor authentication and signed commits for contributors?
A:

Q0688. Should CI secrets (if any appear) be limited to protected branches?
A:

Q0689. Should the demo ISO keep being downloadable by anyone signed in to GitHub, or move to a private location?
A:

Q0690. Should future demo ISOs be uploaded automatically after every passing run, or only on request?
A:

Q0691. Should the demo ISO carry a visible "demo, not for production" notice on the desktop?
A:

Q0692. Should UshaOS store anything about users on any server it runs?
A:

Q0693. Should UshaOS have a written privacy policy before the first public release?
A:

Q0694. Who should write and approve that privacy policy?
A:

Q0695. Should UshaOS follow GDPR and CCPA requirements from the start?
A:

Q0696. Should UshaOS support remote wipe for lost laptops (via Continuity)?
A:

Q0697. Should the system remember Wi-Fi passwords encrypted with the user's login?
A:

Q0698. Should browser and app passwords be stored in KDE Wallet by default, unlocked at login?
A:

Q0699. Should UshaOS publish a list of every network connection the OS makes by itself (and why)?
A:

Q0700. Which security feature would you most like to show in a demo?
A:
