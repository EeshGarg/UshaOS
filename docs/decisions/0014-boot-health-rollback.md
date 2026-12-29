# 0014: Boot health rollback through the ushaos journal

Status: accepted, 2026-12-29 (backlog 45).

## Context
A headless Embedded or Server machine that stops working after a change has
no one at the screen to undo it. Fedora IoT solves this with greenboot:
`required.d` checks fail a boot, `wanted.d` checks only warn, and repeated
failures roll back to the previous rpm-ostree deployment
(competitors/fedora-iot.md). UshaOS keeps Fedora's mutable dnf model, so the
rollback target has to be an ushaos transaction, not an ostree deployment.

## Decision
- Adapt greenboot's model rather than package greenboot. Its rollback is
  rpm-ostree's, and its shell implementation is in maintenance mode while
  being rewritten. Adapting it is a hook of about 50 lines over our own
  journal.
- Checks are executables in `/etc/ushaos/health/required.d` (a failure
  fails the boot) and `/etc/ushaos/health/wanted.d` (logged only). UshaOS
  ships none: the administrator decides what "working" means, and with no
  checks every boot is healthy.
- `ushaos-boot-health.service` runs `ushaos boot-health --reboot` on
  installed systems (not the live session). State lives in
  `/var/lib/ushaos/boot-health.json`.
- Blame: only the newest complete transaction applied since the last
  healthy boot. After 3 failed boots in a row (`--max-failures`) it is
  rolled back with the ordinary journaled rollback, and the machine
  reboots.
- The transaction current at the first run (the image's own profile) is
  the baseline and is never rolled back by this path. Failing hardware on
  a fresh install must not strip the edition. `ushaos revert` remains the
  explicit way back to plain Fedora.
- A failed rollback does not reboot, so there is no reboot loop. The count
  starts again on the next boot.

## Consequences
- Enabled on every edition by preset. It does nothing until an
  administrator adds a check.
- There is no GRUB boot counter. A boot that never reaches multi-user.target
  is not counted, because no ushaos command runs there. greenboot covers that
  case with GRUB's `boot_counter`; adopting it is future work, if a real
  failure needs it.
- Tests: `tests/test_health.py` covers the decision rules and an end-to-end
  fixture rollback. A live install-test that forces a failing check remains
  open (backlog 45).
