# 01. Editions and shared architecture (Q0001–Q0100)

Q0001. Should all six editions stay on Fedora as the base, or do you want any edition (Minima especially) on a different base such as Alpine or Void?
A:

Q0002. If Minima stays on Fedora, is "the smallest practical Fedora" acceptable, even though it will use more RAM and disk than Alpine or Tiny Core?
A:

Q0003. Which edition should ship second, after the flagship desktop: Server, Minima, Absolute, Embedded or Network?
A:

Q0004. Should each edition have its own ISO, or one ISO that asks which edition to install?
A:

Q0005. Should edition names appear in os-release (for example "UshaOS Server"), or should every edition just say "UshaOS"?
A:

Q0006. Is "Usha OS" (with a space) or "UshaOS" (one word) the official spelling in text?
A:

Q0007. Should the flagship's formal name be plain "Usha OS", or should it also have an edition word (for example "Usha OS Desktop") for clarity next to the others?
A:

Q0008. Should Absolute install every capability at first boot, or install them all but leave each disabled until first use?
A:

Q0009. How large may an Absolute install be on disk before it counts as bloated? Give a number, or "no limit".
A:

Q0010. What is the minimum hardware Absolute must run on (RAM, disk, CPU)?
A:

Q0011. What is the minimum hardware Minima must run on?
A:

Q0012. Should Minima support 32-bit x86, given that Fedora dropped it?
A:

Q0013. Is ARM64 required for every edition, or only for some? If only some, which?
A:

Q0014. Is RISC-V a requirement now, or research only?
A:

Q0015. When a user switches edition (for example desktop to server), should their installed apps be kept or removed?
A:

Q0016. Should switching edition be possible from the GUI without a reboot when no kernel change is needed?
A:

Q0017. Should editions be allowed to remove packages that plain Fedora ships by default (for example to make Minima smaller)?
A:

Q0018. Is it acceptable that `ushaos revert` from Minima back to plain Fedora reinstalls packages Minima removed?
A:

Q0019. Should a user be able to combine two editions (for example Server capabilities on the desktop) as a supported setup?
A:

Q0020. Should capabilities that belong to one edition be visible but locked in other editions, or simply available everywhere?
A:

Q0021. Is "Modern Perfection" (MP) a release name for a mid-cycle update, a branch, or a project codename?
A:

Q0022. When MP happens, should it change version numbers (for example 1.5), or be a separate label?
A:

Q0023. What version number should the first public release of the flagship carry?
A:

Q0024. Should UshaOS version numbers follow Fedora's (45, 46), be independent (1.0, 2.0), or be calendar-based (26.12)?
A:

Q0025. Should all editions release together, or each on its own schedule?
A:

Q0026. Should Usha OS follow every Fedora release, or skip some (for example only odd or only even)?
A:

Q0027. How long after a new Fedora release should UshaOS move to it?
A:

Q0028. Should there be a long-term-support line for Server and Embedded, given that Fedora's own support is about 13 months?
A:

Q0029. If LTS is needed, should Server be based on CentOS Stream or RHEL-compatible rebuilds (Rocky, Alma) instead of Fedora?
A:

Q0030. Should the atomic (image-based) Fedora variants (Kinoite, CoreOS, IoT) be supported targets, or stay unsupported as they are today?
A:

Q0031. Should Embedded be built on Fedora IoT, which is already image-based with rollback?
A:

Q0032. Should Server be built on Fedora Server or on Fedora CoreOS?
A:

Q0033. Is it acceptable for different editions to use different update mechanisms (dnf on desktop, image updates on Embedded)?
A:

Q0034. Should UshaOS converge on one update mechanism for all editions eventually? If so, which?
A:

Q0035. Should the `ushaos` tool remain Python-only, or may parts be written in another language (Rust, Go, C++) when that helps?
A:

Q0036. Must `ushaos` keep running on a stock Fedora with nothing extra installed, as today?
A:

Q0037. Should edition profiles live in this repository, or in a separate "editions" repository?
A:

Q0038. Should third parties be able to publish their own profiles (community editions)?
A:

Q0039. If community profiles exist, should UshaOS review and sign them?
A:

Q0040. Should there be a public catalogue of capabilities that users browse in the GUI?
A:

Q0041. Should capabilities be allowed to come from outside Fedora's repositories (for example Brave, Flathub) in every edition, or only on the desktop?
A:

Q0042. Should Absolute include third-party repositories by default, or only Fedora plus Flathub?
A:

Q0043. Should any edition ship proprietary drivers (for example NVIDIA) by default?
A:

Q0044. Should any edition enable RPM Fusion by default?
A:

Q0045. Should UshaOS run its own package repository, or never (and only use upstream ones)?
A:

Q0046. If UshaOS needs to ship its own packages (for example `ushaos` itself as an RPM), where should that repository be hosted?
A:

Q0047. Should `ushaos` be packaged as an RPM for Fedora users who don't use the ISO?
A:

Q0048. Should `ushaos` be submitted to Fedora's official repositories eventually?
A:

Q0049. Should UshaOS try to become an official Fedora Spin or Remix with Fedora's approval?
A:

Q0050. What should happen when Fedora deprecates something an edition depends on (for example X11)?
A:

Q0051. Should any edition keep an X11 session available, or Wayland only?
A:

Q0052. Should the flagship stay on KDE Plasma permanently, or might another desktop be offered as an option?
A:

Q0053. Should Minima's optional lightweight GUI be a specific environment (LXQt, Xfce, a window manager only)? Which?
A:

Q0054. Should Embedded's optional GUI be a kiosk compositor (for example cage) or a full desktop?
A:

Q0055. Should Server's browser administration be Cockpit, or should UshaOS build its own web UI on top of `ushaos`?
A:

Q0056. If Cockpit, may UshaOS write Cockpit plugins for its own features (editions, capabilities, revert)?
A:

Q0057. Should the desktop GUIs be KDE/Qt apps, or web apps that also work in Cockpit?
A:

Q0058. Should there be one "UshaOS Control Center" app on the desktop, or separate small apps per area?
A:

Q0059. Should UshaOS's own settings live inside KDE System Settings as modules, or in a separate app?
A:

Q0060. Should the programmatic API be D-Bus, a REST API, a CLI with JSON output, or several of these?
A:

Q0061. Should the API be usable remotely (over the network) for managing several machines?
A:

Q0062. If remote, should remote management require SSH, or may it use its own authenticated protocol?
A:

Q0063. Should UshaOS manage fleets of machines (many desktops or servers) from one console?
A:

Q0064. Should every API operation be logged for audit, including read-only ones?
A:

Q0065. Should the journal of transactions (`/var/lib/ushaos/transactions`) be kept forever, or pruned?
A:

Q0066. If pruned, after how long or how many transactions?
A:

Q0067. Should UshaOS support undoing a single old transaction while keeping newer ones, where possible?
A:

Q0068. Should `ushaos revert` also remove user data that UshaOS-installed apps created (for example VM images)?
A:

Q0069. Should revert ask before removing apps the user may have come to depend on?
A:

Q0070. After `revert`, should the `ushaos` tool itself remain installed, or remove itself too?
A:

Q0071. Should UshaOS support converting an existing Windows machine to UshaOS in place (keeping files)?
A:

Q0072. Should UshaOS support dual boot with Windows as a first-class, tested setup?
A:

Q0073. Should UshaOS support dual boot with macOS on Intel Macs?
A:

Q0074. Should Apple Silicon Macs be a target (via Asahi Linux)?
A:

Q0075. Should Chromebooks be a target?
A:

Q0076. Should Raspberry Pi be a target for Embedded? Which models?
A:

Q0077. Should other single-board computers be targets (Orange Pi, Rock Pi, Pine64)? Which ones matter to you?
A:

Q0078. Should UshaOS run in WSL (Windows Subsystem for Linux) as a distribution?
A:

Q0079. Should UshaOS publish container images (for example for Server workloads or CI)?
A:

Q0080. Should UshaOS publish cloud images (AWS, Azure, GCP, DigitalOcean)?
A:

Q0081. Should UshaOS publish virtual machine images (qcow2, VMDK, VHDX) for each edition?
A:

Q0082. Should the edition model be documented as a public specification others can implement?
A:

Q0083. Should profiles support "inheritance" beyond `extends` (for example mixins for gaming, development, media)?
A:

Q0084. Should there be role profiles such as "developer", "gamer", "creator", "student" on top of editions?
A:

Q0085. If role profiles exist, should they be chosen at install, at first boot, or anytime in Setup?
A:

Q0086. Should hardware-specific profiles exist (for example "gaming laptop with NVIDIA", "Framework laptop")?
A:

Q0087. Should UshaOS detect the machine and suggest a profile automatically?
A:

Q0088. Should automatic hardware conditionals (like powertop on laptops) ever install without asking?
A:

Q0089. Should the edition chooser in the installer be Anaconda (Fedora's installer) customised, or a separate first-boot app?
A:

Q0090. Should UshaOS replace Anaconda with another installer (for example Calamares)?
A:

Q0091. Should the installer offer disk encryption by default?
A:

Q0092. Which filesystem should be the default for each edition: Btrfs (Fedora's default), ext4, XFS or ZFS?
A:

Q0093. Should ZFS be supported at all, given its licence situation with the kernel?
A:

Q0094. Should Server default to a different partition layout from the desktop?
A:

Q0095. Should every edition use Btrfs snapshots for rollback, once restore points land (ADR 0011)?
A:

Q0096. Should edition switches create a snapshot first automatically?
A:

Q0097. Should UshaOS keep supporting traditional (non-atomic) installs if it later adds image-based editions?
A:

Q0098. Are there capabilities that must never be in any edition (for example telemetry, ads, crypto miners)? List them.
A:

Q0099. Are there capabilities that must always be in every edition, including Minima? List them.
A:

Q0100. Should "the user owns the computer" mean no feature may ever be locked behind an account, payment or online check?
A:
