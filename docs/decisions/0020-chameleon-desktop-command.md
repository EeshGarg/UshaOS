# 0020: Chameleon's `ushaos desktop` command (design)

Status: accepted, 2027-01-01 (owner: "go with your recommendations"). The three questions below are
answered as recommended: Sway is offered as the i3-style environment, the previous environment stays
installed after a switch (`--remove` takes it away), and the default session is machine-wide.

## Goal
Switch the desktop environment (KDE, GNOME, i3) in one command, keep the user's files and settings, and be
able to undo it.

## Proposed interface
- `ushaos desktop` lists the environments, which ones are installed, and which one is the default.
- `ushaos desktop gnome` shows the plan (download size, packages, the session change) and asks. It installs
  the environment from Fedora's repositories and makes it the default login session. `--yes` skips the
  question.
- `ushaos desktop kde` switches back. The other environment stays installed, so switching back and forth
  costs no download.
- `ushaos desktop --remove gnome` removes an environment that is not the default, taking only what it
  brought (the feature-drop path from backlog 49).
- UshaOS Setup gets a "Desktop" page with the same three choices.

## How, with the existing machinery
- Each environment is a feature of the desktop profile (`desktop-gnome`, `desktop-i3`) with its own package
  list: GNOME Shell, its session, Files, Settings and portal; i3 with its status bar, locker and launcher.
  KDE is the base and is always installed. The features go through the same plan, journal, rollback and
  `ushaos revert` as everything else.
- The display manager stays Fedora's Plasma Login Manager (KDE's SDDM fork in Fedora 45). The default
  session is one journaled key, `[Greeter] PreselectedSession` in `/etc/plasmalogin.conf`; the greeter
  prefers it over the last session used (checked in its source, `GreeterState.qml`). On the login screen,
  users can still choose any installed session.
- Built 2027-01-01: `ushaos desktop`, `ushaos desktop kde|gnome|sway|i3` (i3 is Sway), and
  `ushaos desktop NAME --remove`.
- Home directories are not touched. Each environment keeps its own settings side by side.

## Owner questions
1. i3 is an X11 window manager. Fedora 45's KDE is Wayland-only and Fedora is retiring the X11 session.
   Offer **Sway** (Wayland, i3-compatible configuration) in its place, or i3 on X11 while Fedora still
   ships it? Recommendation: Sway, named "i3-style (Sway)".
2. After switching, keep the previous environment installed (fast switching, more disk space) or remove it
   (less disk, a download to switch back)? Recommendation: keep it, with `--remove` available.
3. Machine-wide default (the login screen preselects it for everyone) or per user? Recommendation: a
   machine-wide default. Any user can still pick another session at login.

## Tests (when built)
- Unit: plan for `desktop gnome` adds only that environment's packages and the session file. Switching back
  removes nothing. `--remove` takes only what the feature brought. Rollback restores the original bytes.
- Image: the live boot test switches to each environment, logs in automatically and screenshots the
  session. The health check confirms the session process (gnome-shell, sway).
