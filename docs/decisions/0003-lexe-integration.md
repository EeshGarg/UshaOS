# 0003 .LEXE integration: opt-in feature, prerequisites only

Date: 2026-12-23. Status: accepted (initial; revisit when .LEXE declares a version).

## Context (from the .LEXE project's answer)
- No RPM or prebuilt artifact; the runtime builds from source and installs
  per user under XDG paths, without root.
- Needs `bubblewrap` (sandboxed launch) and optionally `libsodium`.
- Needs unprivileged user namespaces; the launcher fails closed without them.
- It generates its own .desktop handler and MIME declaration (`lexe integrate`)
  and tracks their hashes; statically shipped copies are reported as foreign.
- Developer Preview: package format 0.1 frozen; CLI, integration and layout not.
- Fedora untested by .LEXE so far.

## Decision
- `.LEXE` is the opt-in feature `lexe` (`--enable lexe`, remembered once
  applied, `--disable lexe` to stop managing it). Off in the Desktop profile.
- When enabled, UshaOS installs only Fedora's `bubblewrap` and `libsodium`.
- Planning refuses the feature on systems without user namespaces
  (`kernel.userns`, from `/proc/sys/user/max_user_namespaces`).
- UshaOS ships no static .desktop or MIME files for .LEXE and does not build
  the runtime. Per-user `lexe integrate` belongs to the runtime's installer.

## Revisit when
.LEXE publishes a version or package UshaOS can declare, or a Fedora result.
