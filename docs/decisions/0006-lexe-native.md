# 0006: .LEXE ships natively; signing stays with .LEXE

Status: accepted, 2026-12-23 (owner decision)

## Context
.LEXE's repository carries a pre-release proprietary license that forbids
use in a product and distribution without prior written permission. The
license also reserves its signing, trust and endorsement infrastructure.
UshaOS and its CI artifacts are public.

## Decision
- The owner, who holds .LEXE's copyright, gave written permission on
  2026-12-23 to ship .LEXE natively in UshaOS, noting that .LEXE is
  designed to be open and the signing service is what remains reserved.
  UshaOS therefore ships the .LEXE runtime
  (`lexe`, `lexe-ui`, `lexe-builder`) natively in its images, with .LEXE's
  LICENSE at `/usr/share/licenses/lexe/`.
- **Signing boundary**: UshaOS never ships .LEXE signing keys, publisher
  roots, endorsement chains or trust-store entries of its own, and never
  signs or endorses packages through .LEXE's trust infrastructure. The
  bundled sample is signed with a throwaway key generated and destroyed
  during the build, so it installs as an unknown publisher.
- **No duplicated runtime logic**: binaries come from a pinned .LEXE commit
  built from source. Desktop and MIME registration is the runtime's own
  `lexe integrate`, run per user at login by a systemd user unit, because
  .LEXE's integration is per-user by design.
- **Compatibility contract**: `image/upstream.lock.json` pins the .LEXE
  version (0.1.0) and commit. The ISO health check is the joint
  integration test: runtime present, `lexe integrate --verify`, `lexe
  doctor`, bubblewrap sandbox, sample install and run. A .LEXE bump changes
  the lock in one commit and must pass that test.

Supersedes the "prerequisites only" scope of ADR 0003 for images. The
`lexe` Chameleon feature still provides the runtime's dependencies on
transformed systems.
