# 05. Application compatibility (Q0401–Q0500)

Q0401. Which Windows apps must work on UshaOS for you personally? List them.
A:

Q0402. Which macOS apps must work, if any? List them.
A:

Q0403. Which Android apps must work, if any? List them.
A:

Q0404. Should Wine come pre-installed on the flagship?
A:

Q0405. Should Bottles be the default Windows-app manager, or Lutris, or a UshaOS front end?
A:

Q0406. Should UshaOS build its own compatibility manager GUI, or extend Bottles?
A:

Q0407. Should Proton (Valve's Wine) be usable outside Steam for non-game apps?
A:

Q0408. Should UshaOS keep a database of tested Windows apps with their status?
A:

Q0409. If yes, should it reuse WineHQ's AppDB and ProtonDB data (licences permitting)?
A:

Q0410. Should Windows apps run sandboxed (per-app prefixes, no access to home by default)?
A:

Q0411. Should Windows apps get access to the user's Documents folder by default?
A:

Q0412. Should Microsoft Office be a target (Office 2016 to 2021 run partly under Wine)?
A:

Q0413. Should Adobe apps (Photoshop, Premiere) be a target, knowing support is poor?
A:

Q0414. For apps that will not run under Wine, should UshaOS offer a Windows VM (USHA VM) with app integration (like WinApps)?
A:

Q0415. Should WinApps or a similar "Windows apps in a VM shown as native windows" project be adopted?
A:

Q0416. Is it acceptable for that approach to need a Windows licence the user provides?
A:

Q0417. Should UshaOS help users download Windows installation media for USHA VM?
A:

Q0418. Should UshaOS help users set up macOS VMs, given Apple's licence allows macOS VMs only on Apple hardware?
A:

Q0419. Should Darling (macOS compatibility) be packaged, knowing it runs mostly command-line apps today?
A:

Q0420. Should UshaOS fund or contribute to macOS compatibility research?
A:

Q0421. What counts as "working" for a macOS app: launches, basic use, or full use?
A:

Q0422. Should "AI-assisted compatibility-layer" projects be evaluated even if young? How young is too young?
A:

Q0423. Should Waydroid be pre-installed on the flagship?
A:

Q0424. Should Waydroid include Google Play (GApps), with the licence issues that brings, or stay Google-free?
A:

Q0425. Should Android apps appear in the Start menu like native apps?
A:

Q0426. Should Android apps be installable from F-Droid in the GUI?
A:

Q0427. Should web apps (PWAs) be installable as desktop apps (for example through Brave or Chromium)?
A:

Q0428. Should UshaOS ship a web-app manager (like Linux Mint's Web Apps)?
A:

Q0429. Should .lexe apps be treated as first-class next to Flatpak in the app store?
A:

Q0430. Should .lexe gain a GUI in the compatibility manager?
A:

Q0431. Should the .LEXE runtime version in the image be updated automatically when .LEXE releases?
A:

Q0432. Should .LEXE be enabled by default on the flagship (it is now)?
A:

Q0433. Should .LEXE be in Minima?
A:

Q0434. Should .LEXE be in Server?
A:

Q0435. Should the x86_64-only .LEXE sample be rebuilt for aarch64 by the .LEXE project?
A:

Q0436. Should containerised apps (Distrobox) be offered for apps from other distributions (Ubuntu, Arch)?
A:

Q0437. Should Distrobox be pre-installed?
A:

Q0438. Should the GUI let users run an Ubuntu or Arch app via Distrobox without the terminal?
A:

Q0439. Should Podman be the container engine, or Docker, or both?
A:

Q0440. Should legacy software (DOS, old Windows) be supported through DOSBox or a VM?
A:

Q0441. Should classic game emulators (RetroArch) be included or offered?
A:

Q0442. Should UshaOS run 32-bit Windows apps (needs 32-bit libraries, which Fedora still ships)?
A:

Q0443. Should UshaOS keep 32-bit library support even if Fedora drops it?
A:

Q0444. Should FEX-Emu or Box64 (x86 apps on ARM) be included on ARM editions?
A:

Q0445. Should apps for ARM run on x86 (QEMU user mode) for developers?
A:

Q0446. Should the compatibility manager detect which method fits an app (native, Flatpak, Wine, VM) automatically?
A:

Q0447. Should the manager download installers from the internet itself (for example from vendor sites)?
A:

Q0448. Should apps that need anti-cheat or DRM be listed as "won't work" with an explanation?
A:

Q0449. Should UshaOS report compatibility results back to upstream databases?
A:

Q0450. Should users be able to rate app compatibility in the GUI?
A:

Q0451. Should UshaOS test the top Windows apps automatically in CI under Wine?
A:

Q0452. Which Windows apps should be in that automated test set?
A:

Q0453. Should compatibility status be shown as tiers (Platinum, Gold, Silver, as ProtonDB does)?
A:

Q0454. Should the compatibility manager also handle native Linux apps from tarballs and AppImages?
A:

Q0455. Should apps installed through Wine get a proper uninstall entry in the GUI?
A:

Q0456. Should Windows file associations (.docx to the Windows Office) be offered when the Windows app is installed?
A:

Q0457. Should Windows fonts installed by apps be visible to Linux apps?
A:

Q0458. Should printer and scanner access work for Windows apps?
A:

Q0459. Should USB devices be passed to Windows apps (for example dongles)?
A:

Q0460. Should the VM approach pass through a GPU for heavy Windows apps on capable hardware?
A:

Q0461. Should Looking Glass (low-latency VM display) be included for GPU passthrough setups?
A:

Q0462. Should UshaOS support running Windows games via Steam Proton only, or also via Heroic and Lutris?
A:

Q0463. Should UshaOS ever ship a Windows binary or DLL from Microsoft? (Licensing would usually forbid it.)
A:

Q0464. Should UshaOS ship Microsoft's freely redistributable components (for example Visual C++ runtimes) via winetricks?
A:

Q0465. Should UshaOS run .NET apps natively (Fedora packages .NET)?
A:

Q0466. Should Java apps run out of the box (a JRE pre-installed)?
A:

Q0467. Should the flagship include Flatpak runtimes pre-downloaded to save first-launch time?
A:

Q0468. Should UshaOS offer iOS app compatibility research, even though no practical path exists today?
A:

Q0469. Should the compatibility manager be part of Setup, or its own app?
A:

Q0470. What should the compatibility manager be called?
A:

Q0471. Should compatibility claims in docs and UI be reviewed by a person before publishing?
A:

Q0472. Should "experimental" compatibility features be hidden behind an option?
A:

Q0473. Should UshaOS prefer Flatpak apps (sandboxed) over RPMs for third-party software?
A:

Q0474. Should app permissions (Flatseal-style) be manageable from the GUI?
A:

Q0475. Should Flatseal be pre-installed, or should KDE's own Flatpak permissions page be used?
A:

Q0476. Should apps from unknown sources show a warning before first run?
A:

Q0477. Should UshaOS scan Windows executables for malware before running them (ClamAV)?
A:

Q0478. Should Wine prefixes be backed up with the user's other data?
A:

Q0479. Should Windows apps' data be visible in Dolphin in a friendly location (not hidden .wine folders)?
A:

Q0480. Should "Open with Windows app" appear in Dolphin's context menu?
A:

Q0481. Should Office documents open in a Linux office suite by default, even if a Windows Office is installed?
A:

Q0482. Should UshaOS bundle a PDF editor that matches Adobe Acrobat features (for example Okular plus a form tool)?
A:

Q0483. Should creative-pro workflows (Blender, DaVinci Resolve) be tested and supported?
A:

Q0484. DaVinci Resolve needs specific GPU drivers on Linux. Should UshaOS make it work on supported GPUs?
A:

Q0485. Should audio production (Ardour, Bitwig, PipeWire low-latency) be supported as a role?
A:

Q0486. Should yabridge (Windows VST plugins on Linux) be included for musicians?
A:

Q0487. Should engineering and CAD apps (FreeCAD, KiCad) be pre-installed or offered?
A:

Q0488. Should scientific tools (Jupyter, R, Octave) be offered as a role?
A:

Q0489. Should education apps (KDE Edu) be offered as a role?
A:

Q0490. Should accessibility apps (screen reader, magnifier) be installed by default?
A:

Q0491. Should UshaOS maintain compatibility notes for each audited distribution's killer apps?
A:

Q0492. Should apps that only exist for Ubuntu (.deb) be convertible or runnable (Distrobox, alien)?
A:

Q0493. Should .deb files open with a double-click and run through Distrobox?
A:

Q0494. Should UshaOS support Arch's AUR through Distrobox?
A:

Q0495. Should Nix packages be usable on UshaOS (Nix on Fedora)?
A:

Q0496. Should Homebrew on Linux be supported?
A:

Q0497. Which compatibility layer should get attention first: Windows, Android or macOS?
A:

Q0498. What is the one app whose failure would make UshaOS unusable for you?
A:

Q0499. Should the compatibility manager have an "ask the AI" helper for fixing broken apps?
A:

Q0500. Should compatibility work be measured as "percentage of a fixed app list that works"? Who defines the list?
A:
