# Environment

UshaOS ran in a virtual machine. Nothing here is evidence about physical hardware.

## Virtual machine

| Setting | Value | Basis |
|---|---|---|
| Hypervisor | Microsoft Hyper-V | Host |
| Generation | 2 (UEFI) | Hyper-V settings |
| Secure Boot | On, Microsoft UEFI Certificate Authority template | Hyper-V settings |
| Processors | 4 virtual | Host |
| Memory | 6 GB, fixed | Host |
| Disk | New dynamic VHDX, 40 GB maximum; 16.3 GB on the host afterwards | Launcher script; host |
| Network | Hyper-V Default Switch (NAT) | Launcher script; host |
| First boot device | The ISO, as a virtual DVD | Launcher script |
| Checkpoints | Off | Hyper-V settings |
| Virtual TPM | Off | Hyper-V settings |
| Guest sound | No input or output device found | Recording |

UshaOS itself reported `virt.guest`, `virt.microsoft`, `cpu.vendor.intel` and x86-64 levels v2 to v4.

## Host

| Item | Value |
|---|---|
| Computer | Dual-processor workstation |
| Processors | 2 x Intel Xeon Gold 6252, 2.10 GHz (96 logical processors) |
| Memory | 59,758,518,272 bytes visible to Windows |
| System | Windows 11 Pro for Workstations, build 26200 |

The host was also running unrelated video encoding at about three quarters of its processor capacity. Installation and
responsiveness times from this session are therefore not benchmarks.

## Boot configuration

The ISO's menu offers "Start UshaOS", "Test this media & start UshaOS" (the default) and a basic graphics entry, with a
10-second timeout. Which entry was used was not recorded. The live kernel options were
`quiet rhgb console=ttyS0,115200 console=tty0 root=live:CDLABEL=UshaOS-KDE-Live-45 rd.live.image`, plus `rd.live.check`
for the media test entry.
