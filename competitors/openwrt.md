# OpenWrt

Researched: 2026-12-27. Sources: github.com/openwrt/openwrt,
raw README of github.com/openwrt/luci. openwrt.org returned an Anubis block, so
UCI and wiki pages were not read. Mark every claim from a single aggregator or
from memory as UNVERIFIED. DistroWatch page hits are not market share.

1. **Name:** OpenWrt.
2. **Primary purpose:** Linux OS for embedded network devices with a writable
   filesystem and package management, replacing vendor firmware.
3. **Target audience:** Router and access-point owners and integrators
   (GitHub README).
4. **Architectural foundation:** Own build system (`make menuconfig`, `make`),
   BusyBox/musl (UNVERIFIED, from memory), procd init (UNVERIFIED), package
   manager opkg per the repo README (a move to apk is UNVERIFIED).
5. **Defining features:** UCI, a single text-file configuration layer, with
   `uci commit` applying staged changes and `uci revert` discarding them
   (UNVERIFIED, from memory; the UCI page was blocked). LuCI is the web
   configuration interface; server side uses ucode and rpcd (LuCI README).
6. **Killer features:**
   - LuCI web GUI over a uniform config store: **adapt**. Network edition
     gets a KDE settings module (GUI-first) reading and writing one
     declarative profile, not a web server on the router.
   - UCI staged change then commit/revert: **adapt**. Matches our journal;
     expose "pending changes" in the plan view.
   - Large device and package ecosystem: **reject**; UshaOS is Fedora, not a
     firmware builder.
7. **Competitive advantages:** Runs on very small hardware; huge hardware
   database; mature GUI; active community.
8. **Technical weaknesses:** Own build system and libc, so nothing is
   Fedora-compatible; upgrades often replace flash images; opkg-to-apk
   transition churn (UNVERIFIED).
9. **Upstream source repositories:** https://github.com/openwrt/openwrt
   (mirror of git.openwrt.org), https://github.com/openwrt/luci,
   https://github.com/openwrt/packages.
10. **Relevant source files or components:** UCI config format
    (`/etc/config/*`), LuCI views, rpcd, ubus (UNVERIFIED).
11. **Licensing:** OpenWrt GPL-2.0 (README). LuCI: see its LICENSE file
    (README does not state it; Apache-2.0 UNVERIFIED).
12. **Fedora compatibility:** None directly. Fedora already has NetworkManager,
    firewalld and nftables; Network edition builds on those, not on UCI.
13. **Integration dependencies:** None for the design borrow.
14. **Resource requirements:** Unknown. The README gives no flash/RAM minimum.
15. **Maintenance burden for UshaOS:** Low for design borrow; very high if we
    tried to run OpenWrt userland.
16. **Relevant Usha OS editions:** network (primary); embedded.
17. **Proposed integration strategy:** Network profile is a declarative
    description of interfaces, firewalld zones and nftables rules, applied
    through NetworkManager and firewalld with journaled rollback, plus a
    GUI front end.
18. **Proposed improvements:** Connectivity-confirm before committing (see
    vyos.md) and per-app network control (backlog 28), which UCI lacks.
19. **Measurable criteria for exceeding it:** Every GUI action produces a
    plan diff and a rollback; lockout test (bad rule) recovers automatically
    in a VM. Hardware coverage: not a goal; unknown for comparison.
20. **Testing and regression requirements:** apply -> empty re-plan ->
    rollback for network profile on fixtures; live test in a container for
    firewalld rules; lockout-recovery test in a disposable VM only.
