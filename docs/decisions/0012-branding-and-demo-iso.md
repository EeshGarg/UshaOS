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

## Still open
- **Release identity.** os-release, the Welcome Center and the installer still
  say Fedora, because `fedora-release-identity-kde` supplies that text.
  Text-only branding means UshaOS should name itself there. This is backlog
  41. `ushaos` reads os-release to recognise Fedora, so the change has to
  keep `ID=fedora` (or teach the planner a new identity) and pass the live CI
  job.
- **Public release** still needs the full release gate (ADR 0005).
