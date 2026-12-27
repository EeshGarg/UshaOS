# 03. GUI-first doctrine and system management (Q0201–Q0300)

Q0201. Should every GUI show the exact terminal command it runs, always, or only in an "advanced" view?
A:

Q0202. Should GUIs let the user copy that command to the clipboard?
A:

Q0203. Should GUIs keep a visible history of changes they made, with an undo button per change?
A:

Q0204. Should UshaOS GUIs be written in QML/Kirigami (KDE's modern toolkit), Qt Widgets, or a web toolkit?
A:

Q0205. May GUIs be written in Python (PySide), or should they be C++ for speed and memory?
A:

Q0206. Should the GUIs work identically on Minima's optional lightweight desktop?
A:

Q0207. Should admin actions in GUIs ask for the password each time (polkit), or remember for a few minutes?
A:

Q0208. Which actions count as "destructive" and must always ask for confirmation?
A:

Q0209. Should destructive actions require typing a confirmation word, or is a dialog enough?
A:

Q0210. Should every GUI action be reversible from the same GUI where technically possible?
A:

Q0211. Should package management have a UshaOS GUI, or should KDE Discover be extended?
A:

Q0212. Should the package GUI expose dnf's full power (repos, versions, downgrades, history)?
A:

Q0213. Should users be able to pin a package version from the GUI?
A:

Q0214. Should users be able to see why a package is installed (dependency chain) in the GUI?
A:

Q0215. Should system updates be fully automatic, automatic with notification, or manual?
A:

Q0216. Should updates install offline (at reboot, as Fedora's Discover does) or live?
A:

Q0217. Should kernel updates keep the previous kernel bootable, and how many old kernels?
A:

Q0218. Should a kernel manager GUI let users install other kernels (for example LTS, real-time, CachyOS-style)?
A:

Q0219. Should custom or third-party kernels be supported at all, given Secure Boot signing?
A:

Q0220. Should driver installation (NVIDIA, Broadcom Wi-Fi) be a GUI with one button?
A:

Q0221. For NVIDIA, should UshaOS use RPM Fusion's akmod packages, or the open kernel modules when supported?
A:

Q0222. Should Secure Boot key enrolment (MOK) for drivers be guided by a GUI?
A:

Q0223. Should hardware management include firmware updates through a GUI (fwupd is already installed)?
A:

Q0224. Should virtualization management (USHA VM) stay virt-manager, or get its own GUI sooner?
A:

Q0225. Should container management have a GUI (for example Podman Desktop) on the flagship?
A:

Q0226. Should Docker (moby-engine) stay pre-installed now that Podman exists, or should one be chosen?
A:

Q0227. Should networking keep KDE's network settings, or get a UshaOS network GUI?
A:

Q0228. Should the per-app network sandbox (ushaos-net, ushaos-offline) get a GUI ("block this app from the internet")?
A:

Q0229. Should firewall configuration have a GUI on the desktop (firewalld has firewall-config)?
A:

Q0230. Should the firewall be stricter than Fedora's default on the desktop?
A:

Q0231. Should storage and partitioning use KDE Partition Manager, or a UshaOS GUI?
A:

Q0232. Should the storage GUI manage Btrfs subvolumes, snapshots and quotas?
A:

Q0233. Should the storage GUI manage RAID and LVM?
A:

Q0234. Should disk health (SMART) be monitored and shown in the GUI?
A:

Q0235. Should backup and restore be a GUI built into UshaOS?
A:

Q0236. Should backups go to external drives, network shares, cloud storage, or all?
A:

Q0237. Should scheduled tasks have a GUI (systemd timers and cron)?
A:

Q0238. Should a services GUI let users start, stop and disable systemd services?
A:

Q0239. Should that services GUI warn before disabling services the system needs?
A:

Q0240. Should power management stay KDE's, or add a UshaOS power profile GUI (tuned, powertop)?
A:

Q0241. Should a battery-health and charge-limit GUI be included for supported laptops?
A:

Q0242. Should performance monitoring include a history (for example last 24 hours) by default?
A:

Q0243. Should a GUI for AI provider configuration exist (choose local or cloud, keys, models)?
A:

Q0244. Where should AI provider keys be stored (KDE Wallet, a file, system keyring)?
A:

Q0245. Should a compatibility-layer manager (Wine, Proton, Waydroid, Darling) be one app?
A:

Q0246. Should security configuration (SELinux, firewall, encryption) be in one GUI?
A:

Q0247. Should SELinux denials be explained in plain language in a GUI (setroubleshoot does some)?
A:

Q0248. Should a troubleshooting GUI collect logs and suggest fixes?
A:

Q0249. Should that troubleshooting GUI be able to send a report to UshaOS (with consent)?
A:

Q0250. Should a recovery GUI exist that boots from the ISO and repairs an installed system?
A:

Q0251. Should system recovery include "reset this PC" (reinstall, keep files) like Windows?
A:

Q0252. Should `ushaos verify` (integrity check) have a GUI with a "repair" button?
A:

Q0253. Should repair reinstall packages whose files changed?
A:

Q0254. Should users be able to schedule integrity checks?
A:

Q0255. Should the GUI for rebase/debase (switch, revert) be in Setup, or a separate "Editions" app?
A:

Q0256. Should edition switching show a preview of what will be added and removed?
A:

Q0257. Should edition switching estimate download size and time before starting?
A:

Q0258. Should GUIs work over remote desktop and in browser (Cockpit) as well as locally?
A:

Q0259. Should GUIs support keyboard-only operation fully?
A:

Q0260. Should GUIs support screen readers fully (accessibility tested with Orca)?
A:

Q0261. Should GUIs be translated? Which languages first?
A:

Q0262. Should GUIs follow KDE's Human Interface Guidelines strictly?
A:

Q0263. Should GUIs have a "simple" and an "expert" mode?
A:

Q0264. Should the expert mode be the default for the flagship, given the mandate to expose advanced functionality?
A:

Q0265. Should GUI errors show the raw command output, a plain-language summary, or both?
A:

Q0266. Should the CLI get colour, progress bars and interactive prompts, or stay plain?
A:

Q0267. Should the CLI and GUI share translations?
A:

Q0268. Should every CLI command have a `--json` output for scripting?
A:

Q0269. Should the API have versioning and compatibility guarantees?
A:

Q0270. Should a D-Bus service (ushaosd) run all the time, or only on demand?
A:

Q0271. Should non-admin users be allowed to use parts of the API (for example their own apps)?
A:

Q0272. Should the API support remote calls from the phone (Continuity) for some actions?
A:

Q0273. Should UshaOS provide a TUI (text interface) for Minima and Server consoles?
A:

Q0274. Should Server's browser administration require HTTPS with a real certificate, or allow self-signed?
A:

Q0275. Should browser administration be reachable from the internet, or local network only by default?
A:

Q0276. Should browser administration support two-factor authentication?
A:

Q0277. Should Cockpit (if chosen) be enabled by default on Server?
A:

Q0278. Should Cockpit be available on the flagship too, for managing it from another device?
A:

Q0279. Should UshaOS GUIs be signed or verified in any way?
A:

Q0280. Should GUIs check for UshaOS updates themselves, or leave that to the system updater?
A:

Q0281. Should there be a "settings sync" between machines (Continuity) for UshaOS settings?
A:

Q0282. Should settings be exportable to a file and importable on another machine?
A:

Q0283. Should the whole system configuration be describable in one file (declarative, like NixOS) that `ushaos` applies?
A:

Q0284. If declarative configuration is wanted, should it extend the existing profile TOML format?
A:

Q0285. Should users be able to write their own local profile on top of an edition?
A:

Q0286. Should the GUI generate such a local profile from the user's choices?
A:

Q0287. Should the GUI show a diff between the current system and the profile ("drift")?
A:

Q0288. Should drift be corrected automatically, or only reported?
A:

Q0289. Should every GUI have a matching section in the user documentation?
A:

Q0290. Where should user documentation live: a website, built into the system, or both?
A:

Q0291. Should documentation be in the KDE Help Center?
A:

Q0292. Should the terminal-command display use bash syntax, or a neutral form?
A:

Q0293. Should GUIs log what they did to the system journal with a UshaOS tag?
A:

Q0294. Should UshaOS GUIs be offered upstream to KDE where they are generic?
A:

Q0295. Should UshaOS contribute its improvements to Cockpit upstream?
A:

Q0296. Should UshaOS contribute to Discover rather than build its own store?
A:

Q0297. How much engineering time should go to GUIs versus new capabilities, as a rough ratio?
A:

Q0298. Which single GUI should be built first?
A:

Q0299. Which current terminal-only task frustrates you most and should get a GUI soonest?
A:

Q0300. Should "the terminal is a choice" be tested by a user who never opens a terminal? Who would that tester be?
A:
