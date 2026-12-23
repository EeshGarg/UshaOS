# 0002 Knowledge authorization: least privilege, explicit grants

Date: 2026-12-23. Status: accepted (owner ruling; permanent organizational doctrine).

## Context
A machine-wide "read-only" MrsKnowledge credential could read every project's
L2 compartment without per-project grants. The owner ruled that read-only is an
operation permission, not a classification clearance.

## Doctrine
1. Default-deny on protected compartments; access only by explicit grant from
   the originating project, with expiry, revocation and audit.
2. Project-scoped credentials; no overprivileged credential is adopted for
   convenience, even when it is technically available.
3. A shared organizational compartment holds deliberately published, approved
   contributions; eligible public knowledge is freely discoverable.
4. Classification carries over to derived data: summaries, embeddings,
   indexes and history.
5. Search results, metadata and error messages must not reveal that another
   compartment exists.
6. MrManager administrative authority does not imply knowledge clearance.

UshaOS may use its own compartment and explicitly permitted shared knowledge.

## Enforcement in this repository
- `tools/mrsk_guard.py` checks the credential's actual reach before every
  MrsKnowledge operation and refuses anything broader than: admin on its own
  compartment, read on shared/public, read on foreign compartments listed in
  the uncommitted `.git/info/ushaos-mrsk-grants.json`. It strips the
  machine-wide credential from the environment and keeps search and history
  scoped to the own compartment.
- `tests/test_knowledge_policy.py` covers each rule, checks that violation
  messages name no compartment, and fails if an opaque alias is ever committed.

Enforcement of the platform side (grants, default-deny, audit) belongs to
MrsKnowledge; this repository refuses to rely on anything weaker.
