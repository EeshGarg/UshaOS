# 0007: Product scope from the owner directive of 2026-12-24

Status: accepted (owner directive), 2026-12-24

## Context
Until now the feature scope was frozen to the Chameleon `desktop` profile
with .LEXE prerequisites. The owner's directive of 2026-12-24 lifts that
freeze for the items below. Safety rules, release gates, licensing and
trademark constraints are unchanged.

## Decision
**Included applications** (owner-selected, ship by default): VLC, HandBrake,
qBittorrent, ONLYOFFICE, OBS Studio, Brave (Origin), Ollama, current Python,
C and C++ toolchains, VSCodium, Vim, Docker. Sources follow this order:
Fedora's own repositories, then the vendor's official repository, then
Flathub. Each third-party source and its license are listed in the
"Sources" table once verified; that table is the owner decision CLAUDE.md
requires for third-party repositories.

**Features**, in order of delivery:
1. Chameleon revert and selector: `ushaos revert` returns a system to plain
   Fedora by undoing every UshaOS transaction, newest first; a selector lists
   and switches profiles. Rebasing back to Fedora must always work.
2. Usha key: UshaOS-facing text calls the Super/Windows key the Usha key.
3. Usha+A, I opens the user's AI tool: by default Brave's AI, configurable to
   another provider or any application.
4. USHA VM: a VMware-style manager over QEMU/KVM/libvirt.
5. Per-application network sandboxing.
6. Task manager and device manager (KDE's System Monitor and Info Center,
   reskinned or extended before anything is written from scratch).
7. Definitive support for .LEXE's tux32 runtime (joint with .LEXE; no
   duplicated runtime logic, ADR 0006).
8. Machine-tuned builds: compile an application for the host's instruction
   set when that helps, with an automatic fallback to the generic build.

**Doctrine**: a feature must fix a real failure of Linux, Windows or macOS;
take proven FOSS work where licenses allow; ship a working graphics fallback
on live media (the default NVIDIA path made installation impossible on one
owner machine); and keep a plain-Fedora return path at all times.

## Consequences
- Package additions go through the manifest, so the image stays the applied
  `desktop` profile and `ushaos plan` stays empty after boot.
- Every feature lands with a test that proves it in CI (fixture, container or
  VM), and with a revert path.
- Third-party repositories are removable and recorded, so `ushaos revert`
  can take a system back to Fedora's own sources.

## Sources (researched 2026-12-24 against packages.fedoraproject.org and vendor pages)
| App | Source | Name | Status |
|-----|--------|------|--------|
| VLC | Fedora | `vlc` (3.0.24 in F45) | in the image |
| qBittorrent | Fedora | `qbittorrent` | in the image |
| OBS Studio | Fedora | `obs-studio` | in the image |
| Ollama | Fedora | `ollama` | in the image |
| Python, C, C++ | Fedora | `python3`, `gcc`, `gcc-c++`, `make` | in the image |
| Vim | Fedora | `vim-enhanced` | in the image |
| Docker | Fedora (Moby) | `moby-engine`, `docker-cli` | in the image; no third-party trust needed |
| Brave Origin | Brave's RPM repository (shared with `brave-browser`) | `brave-origin` | free on Linux; Brave's terms grant a personal install licence and no clear right to rebundle, so the image ships the repository definition and installs from Brave on the user's machine (Fedora's own precedent for Chrome). Opt-in: `ushaos apply --enable brave`. The three signing keys in the repository's key file are pinned in the manifest; each is also published on brave.com/signing-keys/ (checked 2026-12-24). The repository file points at the pinned copy, so no key is fetched at apply time. |
| VSCodium | Community RPM repository (paulcarroty) or Flathub | `codium` / `com.vscodium.codium` | same install-on-machine model |
| ONLYOFFICE | Flathub (vendor has no dnf repository) | `org.onlyoffice.desktopeditors` | AGPLv3; install-on-machine via Flathub |
| HandBrake | Not in Fedora (patent-encumbered codecs); RPM Fusion or Flathub | `HandBrake-gui` / Flathub | install-on-machine via Flathub; RPM Fusion stays out unless the owner chooses it |

Fedora's packages follow Fedora's codec policy: VLC and OBS play and encode
what Fedora can legally ship; fuller codec support comes with the
install-on-machine sources above.

## Implementation notes (2026-12-24)
- Flathub apps are opt-in features (`onlyoffice`, `handbrake`, `vscodium`)
  installed system-wide. Flathub is a static remote in
  `/etc/flatpak/remotes.d/flathub.flatpakrepo`. Its signing key is pinned and
  was identical from `dl.flathub.org` and `flathub.org` (fingerprint 6E5C 05D9
  79C7 6DAF 93C0 8135 4184 DD4D 907A 7CAE).
- Flatpak apps and runtimes join the package set as `flatpak:<id or ref>`, so
  they share the journal, the crash recovery and rollback. Rollback removes
  them in the same call as the flatpak RPM, before it.
