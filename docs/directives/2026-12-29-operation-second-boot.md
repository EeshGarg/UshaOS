# Owner directive, 2026-12-29: Operation Second Boot

Summarized, not verbatim: the full text names machines and personal details
that stay out of this public repository. The founder's own words about the
first boot are verbatim in `docs/history/first-human-boot-2026-12-29/FOUNDER-STATEMENT.md`.

The first human boot (2026-12-29) proved the concept; the second must show
measurable improvement. Release gate for the second human boot ISO:

- **P0:** successful installation; installation performance (targets: under
  10 min desktop install on a modern SSD, stretch 6 min; under 30 s boot to
  desktop; no network needed); correct first-boot sequencing (one setup flow,
  no authentication before an account exists, no installer running early);
  reliable package management (one coordinator, external locks respected,
  never bypassed); no regressions.
- **P1:** working Usha utilities (USHA VM, Devices and Drivers, Control Panel,
  shortcuts, application installer); native .LEXE integration (Dolphin, MIME
  types, no second file manager); graphical administration ("you will run your
  software in a GUI and you will be happy"; the terminal stays); display
  configuration; default applications (Brave preferred); shortcuts.
- **P2:** visual refinement keeping the XP-inspired layout with original
  artwork; branding; compatibility; quality of life.

Also: preserve the first boot as history (done: `docs/history/`), an automated
human-boot regression suite, network benchmarks, a competitive analysis, and
status reported on the ladder proposed / implemented / compiled / automated
test passed / VM verified / physical hardware verified / human verified /
blocked. The second ISO carries version, commit, SHA-256, build manifest,
install instructions, changelog, known issues, test results, a performance
comparison and a human verification checklist, and never overwrites the
first-boot image.

Tracking: `docs/backlog.md` items 49-57 and the postmortem.
