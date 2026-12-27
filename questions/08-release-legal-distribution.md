# 08. Releases, legal and distribution (Q0701–Q0800)

Q0701. What must be true before the first public release of the flagship? List the gates you care about.
A:

Q0702. Should the first public release be called beta, preview, or 1.0?
A:

Q0703. Is there a target date for the first public release?
A:

Q0704. Who approves a public release: you alone, or you plus a review?
A:

Q0705. Should a release require a passing install test on real hardware, not only VMs?
A:

Q0706. Which real machines should a release be tested on?
A:

Q0707. Should UshaOS have a website? Which domain?
A:

Q0708. Should the website be part of an existing site, or a new one?
A:

Q0709. Should ISOs be downloadable via torrent as well as direct download?
A:

Q0710. Who pays for download bandwidth if ISOs are hosted outside GitHub?
A:

Q0711. Are GitHub Releases (free for public repositories, 2 GB per file) enough? The flagship ISO is now about 5.9 GB, so it would need splitting or other hosting.
A:

Q0712. Should the ISO be made smaller to fit common limits (for example under 4 GB for FAT32 USB sticks)?
A:

Q0713. Which apps could be removed from the ISO and installed on demand to save space?
A:

Q0714. Should there be a "netinstall" ISO (small, downloads the rest)?
A:

Q0715. Should ISOs be signed with a UshaOS GPG key?
A:

Q0716. Who holds the release signing key, and where (hardware token)?
A:

Q0717. Should the release key be different from any .LEXE key? (CLAUDE.md forbids using .LEXE keys.)
A:

Q0718. Should UshaOS register as a legal entity's product (Usha Corporation of America)? Is that entity formed?
A:

Q0719. Should "UshaOS" be trademarked? In which countries?
A:

Q0720. Has anyone checked that "UshaOS" and "Usha OS" are free to use as names?
A:

Q0721. Should a lawyer review Fedora's trademark guidelines for remixes before public release?
A:

Q0722. Is the text "UshaOS on Fedora Linux" in os-release acceptable to you, as a factual statement of the base?
A:

Q0723. Should UshaOS ask the Fedora Project for permission or a review of its branding?
A:

Q0724. Which licence should UshaOS's own code use? (The repo needs one stated.)
A:

Q0725. Should the licence be permissive (MIT, Apache-2.0) or copyleft (GPL-3.0)?
A:

Q0726. Should contributors sign a CLA, or use a DCO sign-off?
A:

Q0727. Should documentation use a different licence (for example CC BY-SA)?
A:

Q0728. Should UshaOS publish the source for every package in the ISO (GPL obligation)? Fedora publishes SRPMs; is pointing to Fedora enough?
A:

Q0729. Should UshaOS keep a copy of the exact source RPMs for each ISO it distributes, to meet GPL obligations independently?
A:

Q0730. Should third-party components (Brave, ONLYOFFICE) be reviewed for redistribution rights before the ISO includes them?
A:

Q0731. Are media codecs with patent risk (H.264, HEVC) acceptable to include in your jurisdiction?
A:

Q0732. Should UshaOS be distributed outside the United States? Any countries to avoid (export rules)?
A:

Q0733. Should encryption export rules be reviewed for the ISO?
A:

Q0734. Should UshaOS have terms of use for its downloads?
A:

Q0735. Should UshaOS accept donations?
A:

Q0736. Should UshaOS ever charge money (for example for support, Absolute, or Server features)?
A:

Q0737. If it charges, what would be paid and what stays free?
A:

Q0738. Should there be paid support for businesses?
A:

Q0739. Should UshaOS partner with hardware vendors to preinstall it?
A:

Q0740. Should UshaOS sell hardware with UshaOS preinstalled (like System76)?
A:

Q0741. Should the release process be documented publicly?
A:

Q0742. Should every release have release notes written for normal users?
A:

Q0743. Should release notes list every package change, or highlights only?
A:

Q0744. Should UshaOS keep a public changelog in the repository?
A:

Q0745. Should main be protected so only you can merge (as now)?
A:

Q0746. Should rapid-fire/experimental/iso be merged into main now? (It holds the ISO work since 37f6c2b.)
A:

Q0747. How often should experimental work be merged into main: per feature, weekly, or per release?
A:

Q0748. Should merges to main require a passing ISO run, not only unit CI?
A:

Q0749. Should UshaOS use pull requests for its own work, even with one developer, for the review trail?
A:

Q0750. Should outside contributors be invited now, or after the first release?
A:

Q0751. Should there be a code of conduct?
A:

Q0752. Should there be a public issue tracker for users?
A:

Q0753. Should there be a forum, Discord, Matrix or Reddit community?
A:

Q0754. Who would moderate a community space?
A:

Q0755. Should UshaOS have a social media presence? Which platforms?
A:

Q0756. Who may speak publicly for UshaOS?
A:

Q0757. Should UshaOS write a public announcement when the first preview is ready?
A:

Q0758. Should UshaOS be submitted to DistroWatch?
A:

Q0759. Should UshaOS seek press coverage at launch?
A:

Q0760. Should UshaOS's development (AI-assisted) be disclosed publicly? How?
A:

Q0761. Should commit messages keep the AI co-author line publicly?
A:

Q0762. Should hourly reports in `reports/` stay in the public repository?
A:

Q0763. Should competitor notes in `competitors/` stay public?
A:

Q0764. Should the legislature records stay outside the public repository (as now)?
A:

Q0765. Should the repository move to an organisation account (for example github.com/ushaos) instead of a personal one?
A:

Q0766. Should UshaOS mirror its repository to GitLab or Codeberg?
A:

Q0767. Should UshaOS use Fedora's Copr service to build its own RPMs?
A:

Q0768. Should UshaOS's package repository (if any) be signed with its own key?
A:

Q0769. Should updates to UshaOS's own tools come through dnf (RPM), or through `ushaos self-update`?
A:

Q0770. Should old ISOs stay downloadable, and for how long?
A:

Q0771. Should UshaOS support upgrading from one UshaOS release to the next in place?
A:

Q0772. Should Fedora major upgrades (for example 45 to 46) be done with `dnf system-upgrade` as Fedora does, or a UshaOS tool?
A:

Q0773. Should UshaOS hold back Fedora upgrades until its own CI passes on the new release?
A:

Q0774. Should UshaOS run a CI job against Fedora Rawhide to catch breakage early?
A:

Q0775. Should UshaOS test its ISOs on Fedora's beta before each Fedora release?
A:

Q0776. Should UshaOS report bugs it finds to Fedora, KDE and other upstreams? Who files them under whose name?
A:

Q0777. Should upstream bug reports be filed under your account, a UshaOS account, or not at all?
A:

Q0778. Should UshaOS maintain patches to upstream packages, or only configuration?
A:

Q0779. How many downstream patches is too many (a limit, as the mandate warns about forks)?
A:

Q0780. Should UshaOS's dependency on .LEXE be pinned to releases rather than commits once .LEXE has releases?
A:

Q0781. Should .LEXE and UshaOS release together?
A:

Q0782. Should UshaOS publish a public roadmap?
A:

Q0783. Should the public roadmap show dates, or only order?
A:

Q0784. Should feature requests from users be voted on publicly?
A:

Q0785. Should the internal legislature's decisions affect the public roadmap?
A:

Q0786. Should demo ISOs be shared with specific people before release? Who?
A:

Q0787. Should UshaOS run a closed beta? How many testers?
A:

Q0788. Should testers sign anything (NDA) before the public release?
A:

Q0789. Should the ISO include a "send feedback" app for testers?
A:

Q0790. Should UshaOS track how many people downloaded each ISO?
A:

Q0791. Should UshaOS have an end-of-life policy for each release?
A:

Q0792. Should EOL releases show a warning on the desktop?
A:

Q0793. Should UshaOS keep compatibility with Fedora's own documentation, so Fedora guides still apply?
A:

Q0794. Should UshaOS's docs say plainly which parts are Fedora's and which are UshaOS's?
A:

Q0795. Should the About page in System Settings credit Fedora and KDE?
A:

Q0796. Should UshaOS sponsor or donate to upstream projects it depends on (Fedora, KDE)?
A:

Q0797. Should UshaOS join the KDE e.V. supporting membership or similar programmes?
A:

Q0798. Should UshaOS present at conferences (Flock, Akademy, FOSDEM)?
A:

Q0799. What would make the first public release a success in your eyes (downloads, feedback, a specific user)?
A:

Q0800. What must never be said in public about UshaOS (claims to avoid)?
A:
