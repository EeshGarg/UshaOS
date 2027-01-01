# 0012: Text-only branding, a "Start" menu, and an owner-approved demo ISO

Status: accepted, 2026-12-26 (owner decision)

## Decision
The owner decided (2026-12-26):
- **Branding is text only, for now.** UshaOS is named in text and has no logo.
  Fedora's logos are already replaced by `generic-logos` (ADR 0005).
- **The application launcher reads "Start".** It is the Windows label, and it
  says what the button does.
- **A demo ISO is wanted**, to run in USHA VM on the owner's Fedora system.
  This is a demo copy, not a public release.

## How
- The Start label: Plasma has no system-wide default for the launcher's label.
  At each user's first login, `/usr/libexec/ushaos/start-label` (autostart)
  sets the Kickoff widget's `menuLabel` to "Start" through plasmashell's own
  scripting interface. A user who renames it later keeps their choice. The
  health check `start-label` confirms it in the live session.
- The demo ISO: an `iso` run that passes every boot test and the install and
  update test also uploads the ISO as the 14-day artifact `ushaos-demo-iso`.
  An untested image is never offered.
  - The repository is public, so anyone signed in to GitHub can download the
    artifact for 14 days. The owner chose this option knowing that.
  - It is not a release: no tag, no release page, no announcement.

- The text identity (added 2026-12-26, backlog 41): the base profile's
  `[identity] name = "UshaOS"` makes the planner write `/etc/os-release` as
  Fedora's `/usr/lib/os-release` with `NAME="UshaOS"` and
  `PRETTY_NAME="UshaOS <version> (<edition>)"` (until 2027-01-01 "UshaOS on
  Fedora Linux <version> (<edition>)"; the founder, second human boot: "rip
  out all fedora naming", backlog 67) and `DEFAULT_HOSTNAME="ushaos"`.
  `PRETTY_NAME` is what the installer title, the login banner and the boot
  entries show. `LOGO` is dropped, because the branding is text only.
  - `ID`, `VERSION_ID` and `VARIANT_ID` stay Fedora's. Tools, `dnf
    system-upgrade` and the planner's own compatibility check keep working.
  - Fedora ships `/etc/os-release` as a symbolic link. The journal records
    the link, and rollback or `ushaos revert` puts the link back rather than
    a copy. The live CI job compares the link before and after.
  - The override is computed from `/usr/lib/os-release`, so after a Fedora
    upgrade the next plan rewrites it with the new version.
  - This also names the system "UshaOS" on any Fedora where `ushaos apply`
    runs, not only in the image. That is the point of the identity, and
    `revert` undoes it.
  - It says "on Fedora Linux": that is a factual statement of the base, not
    a use of Fedora's logo.

## Still open
- **The installer** may still say Fedora wherever it reads its own product
  configuration instead of os-release. To be measured on the next ISO run.
- **Public release** still needs the full release gate (ADR 0005).
