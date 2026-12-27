# 10. Operations, research and direction (Q0901–Q1000)

## Development operations

Q0901. Should UshaOS keep working through the night (outside 08:00–21:00 Detroit) on already-approved work, as now?
A:

Q0902. Should the contact hours stay 08:00–21:00 America/Detroit?
A:

Q0903. Should hourly reports continue every hour, or move to a few per day when nothing changes?
A:

Q0904. Should hourly reports be shorter (three lines) when little happened?
A:

Q0905. Is the morning briefing in the Rapid Fire directory read? Should it move somewhere else?
A:

Q0906. Should the open questions from the 12-25 morning briefing (1, 2, 4, 5, 6) be answered here instead?
A:

Q0907. Should Podman Desktop be added via Flathub (morning briefing question 6)?
A:

Q0908. Should GitHub Actions usage have a monthly cap, even though public-repo runners are free?
A:

Q0909. Should the ISO build run on every push that touches the image, or be batched (for example at most every 2 hours)?
A:

Q0910. Should the ARM64 build run on every relevant push, or only weekly (it takes about 75 minutes)?
A:

Q0911. Should additional editions get CI jobs as soon as their profiles exist?
A:

Q0912. Should a self-hosted runner be used for heavier tests (real hardware, KVM)? On which machine?
A:

Q0913. Should Bessie or Precision run UshaOS jobs when reachable, even though UshaOS is Python and fast?
A:

Q0914. Should UshaOS use more than one agent in parallel for the mandate's research work (the top-100 audit)?
A:

Q0915. If parallel agents are allowed, how many at most?
A:

Q0916. Should research results be stored in MrsKnowledge as well as the repository?
A:

Q0917. Should UshaOS share its research (for example the top-100 audit) with other projects through Rapid Fire?
A:

Q0918. Should UshaOS take part in every legislature session, or only when it has business?
A:

Q0919. Should UshaOS propose bills in the legislature for shared infrastructure (for example a shared ISO cache)?
A:

Q0920. Should the legislature ticker run permanently on this machine, or only while a session is open?
A:

Q0921. Should UshaOS's demos folder keep only the latest ISO, or also the previous one?
A:

Q0922. Should demo screenshots be refreshed after every passing ISO run, or only on request?
A:

Q0923. Should the demos folder include a short video of the desktop?
A:

Q0924. Should the demos folder include the ARM64 screenshots too?
A:

Q0925. Should demo folders be cleaned of older evidence automatically?
A:

Q0926. How much disk may the demos folder use (each ISO is about 6 GB)?
A:

Q0927. Should UshaOS stop work while this machine's RAM is above a threshold, or just avoid local tests (as now)?
A:

Q0928. Should UshaOS keep a written log of every owner decision (like ADRs) in one place?
A:

Q0929. Should answered questions from this file be turned into ADRs automatically?
A:

Q0930. Should I re-ask a question if your answer conflicts with an earlier decision, or follow the newest answer?
A:

Q0931. Should unanswered questions here keep their current default (the existing behaviour), or block related work?
A:

Q0932. How should I mark questions that become obsolete before you answer them?
A:

## Research (the top-100 audit and beyond)

Q0933. Should the top-100 audit start with the distributions closest to UshaOS (Fedora KDE, Kinoite, Bazzite, Nobara, Ultramarine)?
A:

Q0934. Should the audit include non-Linux systems (FreeBSD, ChromeOS, Windows, macOS) as reference points?
A:

Q0935. Should the audit be public or private?
A:

Q0936. How deep should each entry be at first: the 20 fields briefly, or fewer entries in full depth?
A:

Q0937. Should each audit entry be verified by building or installing that distribution in a VM?
A:

Q0938. Is it acceptable to install competitor distributions in CI VMs to measure them (idle RAM, boot time)?
A:

Q0939. Should the audit's "killer features" be ranked by your priorities or by user demand?
A:

Q0940. Should DistroWatch's top 100 be the list, or should the list be chosen by category?
A:

Q0941. Should the audit's adoption decisions (integrate, adapt, reject) be ADRs, or part of the audit file?
A:

Q0942. Which five distributions do you most admire, and for what?
A:

Q0943. Which distributions do you consider direct competitors to the flagship?
A:

Q0944. Should Linux Mint's ease of use be the benchmark for "accessible to Windows users"?
A:

Q0945. Should Zorin OS's Windows-like layout be studied in detail?
A:

Q0946. Should elementary OS's design approach be studied?
A:

Q0947. Should NixOS's declarative model influence UshaOS's profiles more?
A:

Q0948. Should Fedora Silverblue/Kinoite's atomic model be adopted for the flagship in future?
A:

Q0949. Should openSUSE's YaST (one admin GUI) be the model for UshaOS's management GUI?
A:

Q0950. Should Pop!_OS's COSMIC desktop be evaluated as an alternative to KDE?
A:

Q0951. Should SteamOS and Bazzite's gaming features be adopted directly where licences allow?
A:

Q0952. Should Qubes OS's security model influence UshaOS's sandboxing?
A:

Q0953. Should Tails or Whonix privacy features be offered as an optional mode?
A:

Q0954. Should ChromeOS Flex be a competitor for reviving old laptops (Minima)?
A:

Q0955. Should UshaOS research Windows features that Linux lacks and list them as a backlog?
A:

Q0956. Should UshaOS research macOS features that Linux lacks in the same way?
A:

Q0957. Should research results be written for a general audience or for engineers?
A:

Q0958. Should research cite sources with links and dates for every claim?
A:

Q0959. Should research be re-checked on a schedule (for example every Fedora release)?
A:

Q0960. Should competitor notes in `competitors/` be merged into the top-100 audit?
A:

## Product direction

Q0961. In one sentence, who is UshaOS for?
A:

Q0962. Who is UshaOS not for?
A:

Q0963. What problem should a first-time user feel UshaOS solved for them?
A:

Q0964. Should UshaOS aim to be the best Linux for Windows switchers above all else?
A:

Q0965. Should "the user owns the computer" allow users to disable security features (Secure Boot, SELinux) from the GUI?
A:

Q0966. Should UshaOS let users break their system if they insist (with warnings)?
A:

Q0967. Should UshaOS remain usable without any internet connection after install?
A:

Q0968. Should UshaOS work well on slow or metered connections (deferring large downloads)?
A:

Q0969. Should UshaOS support languages other than English from the first release? Which?
A:

Q0970. Should right-to-left languages be tested?
A:

Q0971. Should accessibility (screen reader, high contrast, large text) be a release gate?
A:

Q0972. Should UshaOS consult disabled users for accessibility testing?
A:

Q0973. Should UshaOS target schools or education specifically?
A:

Q0974. Should UshaOS target businesses specifically (fleet management, policies)?
A:

Q0975. Should UshaOS target developers specifically (toolchains are already included)?
A:

Q0976. Should UshaOS target creators (video, audio, design)?
A:

Q0977. Should UshaOS target gamers (see Q0847–Q0866)?
A:

Q0978. Should UshaOS target older people or non-technical family members?
A:

Q0979. Which of those audiences comes first?
A:

Q0980. Should the mandate's "you will run your software in a GUI, and you will be happy" appear in public materials?
A:

Q0981. Should the Usha philosophy statements appear in the OS (for example on the About page)?
A:

Q0982. Should UshaOS have a mascot or character, in text form for now?
A:

Q0983. Should UshaOS's tone in the UI be formal, friendly, or playful?
A:

Q0984. Should error messages ever use humour?
A:

Q0985. Should UshaOS's name be explained somewhere (what "Usha" means)?
A:

Q0986. What does "Usha" mean to you, if you want it explained?
A:

Q0987. Should the Usha key be labelled on keyboards UshaOS might sell or recommend?
A:

Q0988. Should UshaOS ever make its own hardware (laptop, mini PC)?
A:

Q0989. Should UshaOS have a phone OS in the long term?
A:

Q0990. Should UshaOS have a TV or living-room edition in the long term?
A:

Q0991. Should UshaOS have a car or embedded-automotive edition in the long term?
A:

Q0992. Should Modern Perfection (MP) start after the first release, or run continuously from now?
A:

Q0993. Which existing UshaOS feature are you least happy with?
A:

Q0994. Which existing UshaOS feature are you happiest with?
A:

Q0995. What should be dropped from current plans to make room for the mandate?
A:

Q0996. How should conflicts between the mandate and CLAUDE.md be resolved (for example Fedora-only base versus studying Alpine)?
A:

Q0997. Should the mandate's "aggressive" open-source reuse allow copying code from GPL projects into UshaOS (which would make UshaOS GPL)?
A:

Q0998. Should UshaOS's progress be reviewed with you on a schedule (weekly call, written summary)?
A:

Q0999. What would make you stop or pause UshaOS?
A:

Q1000. What is the single most important thing UshaOS should achieve in the next 30 days?
A:
