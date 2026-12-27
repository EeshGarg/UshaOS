# 09. Hardware, performance, gaming and AI (Q0801–Q0900)

## Hardware

Q0801. Which machines do you own that UshaOS should run on? List make, model, CPU, GPU and RAM.
A:

Q0802. Which of those machines may be used for real-hardware testing (wiping or dual booting)?
A:

Q0803. Is any machine available with an NVIDIA GPU for driver testing?
A:

Q0804. Is any machine available with an AMD GPU?
A:

Q0805. Is any machine available with Intel Arc graphics?
A:

Q0806. Is a laptop available for battery and sleep testing?
A:

Q0807. Should NVIDIA's proprietary driver be installed automatically when an NVIDIA GPU is detected?
A:

Q0808. Should Nouveau/NVK (open NVIDIA drivers) be preferred where they perform well enough?
A:

Q0809. Should hybrid graphics (laptop iGPU plus dGPU) switching have a GUI?
A:

Q0810. Should Broadcom Wi-Fi drivers (proprietary) be installed automatically when needed?
A:

Q0811. Should printers be set up automatically (driverless IPP printing is the default)?
A:

Q0812. Should scanner support (SANE) be pre-installed?
A:

Q0813. Should fingerprint readers be set up in first-run Setup?
A:

Q0814. Should Bluetooth be on by default?
A:

Q0815. Should UshaOS maintain a hardware compatibility list?
A:

Q0816. Should users be able to submit hardware reports (like linux-hardware.org)?
A:

Q0817. Should firmware updates via fwupd be automatic?
A:

Q0818. Should UshaOS support Thunderbolt docks and eGPUs as tested setups?
A:

Q0819. Should multi-monitor setups with different scaling be a tested target?
A:

Q0820. Should high-refresh-rate and VRR displays be enabled automatically?
A:

Q0821. Should the graphics fallback (nomodeset) also offer a software-rendering desktop if the GPU fails entirely?
A:

Q0822. Should the ARM64 image be tested on real ARM hardware (for example a Raspberry Pi 5 or an Ampere machine)?
A:

Q0823. Should the ARM64 image install to disk in CI (needs an install test under emulation, which is slow)?
A:

Q0824. Should the ARM64 demo ISO be published like the x86_64 one?
A:

## Performance

Q0825. Which performance numbers matter most to you: boot time, idle RAM, app launch, battery?
A:

Q0826. What boot time (power-on to desktop) should the flagship target on your hardware?
A:

Q0827. What idle RAM should the flagship target after login?
A:

Q0828. Should UshaOS publish its performance numbers next to Fedora KDE, Windows 11 and Ubuntu on the same hardware?
A:

Q0829. Should performance be measured on real hardware for publication, or are CI VMs enough?
A:

Q0830. Should a regression in boot time or RAM fail CI (with a threshold)?
A:

Q0831. Which threshold: for example a 10% increase over the last release?
A:

Q0832. Should services that most users don't need be disabled by default to save RAM (for example Akonadi, Baloo indexing)?
A:

Q0833. Should file indexing (Baloo) be off, limited to file names, or full content?
A:

Q0834. Should Akonadi (KDE's PIM service) be removed if no KDE PIM apps are installed?
A:

Q0835. Should zram size and swappiness be tuned beyond Fedora's defaults?
A:

Q0836. Should the CPU scheduler be tuned (for example sched-ext schedulers like scx_lavd) for desktop responsiveness?
A:

Q0837. Should ananicy-cpp or similar auto-priority daemons be used?
A:

Q0838. Should `ushaos run` priorities be applied automatically to known heavy apps (compilers, browsers)?
A:

Q0839. Should the system preload frequently used apps (preload) to speed launch?
A:

Q0840. Should power profiles switch automatically between AC and battery?
A:

Q0841. Should laptop battery life be measured in CI-like tests on real hardware? Who runs them?
A:

Q0842. Should UshaOS use a performance-tuned kernel (for example CachyOS patches), or stay on Fedora's kernel?
A:

Q0843. Should packages be rebuilt for x86-64-v3 for speed (as CachyOS does), knowing it would fork Fedora's packages?
A:

Q0844. Should multithreaded compression (zstd) be used for the ISO and updates (Fedora already uses zstd)?
A:

Q0845. Should dnf parallel downloads be raised from Fedora's default?
A:

Q0846. Should UshaOS measure and publish the cost of each capability (RAM, disk, boot time) in the capability matrix?
A:

## Gaming

Q0847. Should gaming be a first-class role on the flagship?
A:

Q0848. Should Steam be pre-installed, offered in Setup, or left to the user?
A:

Q0849. Steam needs RPM Fusion or Flathub. Which source should UshaOS use?
A:

Q0850. Should Heroic (Epic, GOG) and Lutris be offered for non-Steam games?
A:

Q0851. Should GameMode and MangoHud be pre-installed?
A:

Q0852. Should Gamescope (Valve's game compositor) be available as a session, like SteamOS?
A:

Q0853. Should UshaOS offer a "Big Picture" console mode at boot for living-room PCs?
A:

Q0854. Should UshaOS compete with Bazzite and SteamOS for gaming, or leave that to them?
A:

Q0855. Should controller support (Xbox, PlayStation, Switch) work out of the box (needs kernel modules and udev rules)?
A:

Q0856. Should anti-cheat compatibility (for example EasyAntiCheat with Proton) be tracked publicly?
A:

Q0857. Should handheld PCs (Steam Deck, ROG Ally, Legion Go) be targets?
A:

Q0858. Should game streaming (Sunshine and Moonlight) be pre-installed?
A:

Q0859. Should UshaOS include emulators for consoles (with the legal limits on BIOS and games)?
A:

Q0860. Should game performance be benchmarked against Windows on the same hardware?
A:

Q0861. Which games will you test personally?
A:

Q0862. Should Discord be offered in Setup?
A:

Q0863. Should OBS (already installed) get a gaming capture preset?
A:

Q0864. Should the GPU's overclocking and fan control (CoreCtrl, LACT) be offered?
A:

Q0865. Should RGB lighting control (OpenRGB) be offered?
A:

Q0866. Should VR headsets be supported (Monado, ALVR, SteamVR)?
A:

## AI

Q0867. What should the built-in AI do first: answer questions, help with system tasks, write text, or code?
A:

Q0868. Should Ollama stay pre-installed (it is now), knowing models are large to download?
A:

Q0869. Should a small local model be pre-downloaded in the ISO, so AI works offline from the first boot?
A:

Q0870. If so, how large may that model be (it would grow the ISO)?
A:

Q0871. Should the AI run only on the GPU, or also on CPU (slower) for machines without a suitable GPU?
A:

Q0872. Should AI features be off by default and enabled in Setup?
A:

Q0873. Should the AI have access to files, with permission per folder?
A:

Q0874. Should the AI be able to change system settings through `ushaos` (with confirmation)?
A:

Q0875. Should the AI explain errors (for example from the troubleshooting GUI)?
A:

Q0876. Should the AI help with app compatibility (diagnosing Wine failures)?
A:

Q0877. Should the AI be reachable by voice?
A:

Q0878. Should UshaOS use a specific cloud AI by default when the user opts in? Which?
A:

Q0879. Should the AI's conversations be stored locally, and for how long?
A:

Q0880. Should UshaOS's AI work in other apps (system-wide writing help, like Apple Intelligence)?
A:

Q0881. Should AI-generated actions be marked as such in the change history?
A:

Q0882. Should the AI launcher's keyboard shortcut stay Usha+A, then I?
A:

Q0883. Should AI features be available on Minima and Server (for example a web UI assistant)?
A:

Q0884. Should Server offer GPU-backed AI hosting (Ollama server, vLLM) as a capability?
A:

Q0885. Should UshaOS integrate an AI image generator (for example ComfyUI) as an option?
A:

Q0886. Should AI models be managed (download, delete, update) from a GUI?
A:

Q0887. Should AI usage be metered or limited to protect battery?
A:

Q0888. Should NPUs (AI accelerators in new laptops) be supported as they gain Linux drivers?
A:

Q0889. Should the AI be able to read the screen (screen understanding), with permission?
A:

Q0890. What must the AI never do on a user's machine?
A:

## Measurement and evidence

Q0891. Should every performance claim in reports link to the CI run that measured it (as reports do now)?
A:

Q0892. Should real-hardware measurements be stored in the repository?
A:

Q0893. Should measurements include the exact hardware and settings used?
A:

Q0894. Should UshaOS keep a long-term chart of boot time and RAM per release?
A:

Q0895. Should benchmarks against competitors be run by UshaOS only, or reproducible by anyone with published scripts?
A:

Q0896. Should benchmark scripts be part of the repository?
A:

Q0897. Should a benchmark that shows UshaOS worse than a competitor be published too?
A:

Q0898. Should benchmarks use Phoronix Test Suite?
A:

Q0899. Should user-workflow benchmarks (time to finish a task) be measured with real users?
A:

Q0900. Which single benchmark would convince you UshaOS is improving?
A:
