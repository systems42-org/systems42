---
id: ISS-017
type: issue
title: How are IDs allocated when pages are created on parallel branches?
status: resolved
created: 2026-10-09
updated: 2026-12-02
sources: ["[[SRC-007-team-meeting-2026-10-12]]", "[[SRC-008-backlog-structuring-requirements]]"]
related: ["[[DT-003-capture]]", "[[DT-004-inspect]]", "[[ISS-008-clarify-loop-is-referenced-but-undefined]]", "[[ISS-009-inspect-vocabulary-collides-with-constraint-type]]", "[[CON-003-systems42-is-built-with-systems42]]", "[[FR-003-configurable-requirements-hierarchy]]", "[[FR-009-decision-records]]", "[[FR-020-block-scoped-requirement-ids]]", "[[FR-021-move-a-requirement-to-another-building-block]]", "[[FR-022-hierarchical-sub-indexes]]"]
tags: [issue]
severity: major
kind: gap
raised-by: agent
resolved: 2026-12-02
---

# How are IDs allocated when pages are created on parallel branches?

**What's unresolved.** `CLAUDE.md` requires IDs of the form `TYPE-NNN` that
are "stable and never reused", and the agent picks the next free number in the
working tree. That works for a single writer. When two branches capture in
parallel, each sees the same "next free" number, and the collision only becomes
visible at merge time. Even then, Git does not report it, because the filenames
differ in their slug (`GLO-001-capture.md` vs `GLO-001-living-spec.md`). No
convention says how IDs are allocated across branches.

**Affects.** Every content type and every ADR; the `id:` field, filenames,
wikilinks and `_system/index.md`. Concretely, the pages renumbered in the
PR #2 merge: [[DT-003-capture|GLO-003]], [[DT-004-inspect|GLO-004]],
[[ISS-008-clarify-loop-is-referenced-but-undefined|ISS-008]],
[[ISS-009-inspect-vocabulary-collides-with-constraint-type|ISS-009]],
SRC-005, SRC-006, ADR-0029,
ADR-0030. Also
[[CON-003-systems42-is-built-with-systems42|CON-003]]: dogfooding in a shared
repo makes parallel branches the normal case.

**Context / evidence.**
- 2026-10-09, merging `main` into PR #2 (`create-skill-for-capture-and-ingest-inspect`):
  `pg-bootstrap` (PR #6) and PR #2 both started from an empty wiki and both
  numbered from 001. GLO-001/002, ISS-001/002, SRC-001/002 and [[DR-028-systems42-built-with-itself|DR-028]] meant
  different things on each side. Git reported only text conflicts in
  `_system/index.md` and `_system/log.md`. The human decided to keep `main`'s
  IDs and renumber PR #2's pages; see the `merge` entry of that date in
  `_system/log.md`.
- **The ID space also holds ghosts.** ADRs inherited from an earlier project
  still reference ISS-009 to ISS-016 (e.g. `ISS-009-worklist-stub-strategy` in
  ADR-0015/0017/0018, `ISS-010-context-diagram-projection-audit-loop` in
  [[DR-013-data-flows-as-edges-context-diagram-as-projection|DR-013]]/0018/0026, ISS-016 in ADR-0020), and the dashboard code cites
  ISS-010. None of these pages exist here. The renumbering assigned ISS-009 to
  a new page, so ISS-009 now means two things depending on where it is read.
  This issue took ISS-017 to stay clear of all referenced numbers.

- **Idea from the team meeting of 2026-10-12** ([[SRC-007-team-meeting-2026-10-12|SRC-007]]):
  *no IDs for requirements* — requirements are structured as a tree
  ([[FR-003-configurable-requirements-hierarchy|FR-003]]), so IDs are not
  needed; IDs possibly only for decisions ([[FR-009-decision-records|FR-009]]).
  The minutes word it as a decision, but the human clarified on 2026-10-13
  that the discussion is **not finished**: an idea, not an agreed requirement.
  It is a variant of option 5 below. It differs from
  [[SRC-008-backlog-structuring-requirements|SRC-008]], which proposes IDs
  unique per building block rather than globally — captured as option 7 below.
- **Second collision, 2026-10-13.** The meeting capture (PR #14, on `main`) and
  the capture of [[SRC-008-backlog-structuring-requirements|SRC-008]] (local)
  both started from the same `main` and both claimed SRC-007, GLO-005 and
  FR-003 … FR-009 — and, worse, captured overlapping requirements as separate
  pages. Git again reported only `_system/index.md`/`_system/log.md`; the push
  was rejected as non-fast-forward. The human kept `main`'s pages as canonical;
  SRC-008's pages were renumbered (SRC-008, GLO-006 … GLO-012, FR-019 … FR-022)
  and its overlapping requirements merged into FR-003/FR-004/FR-005. See the
  `capture` entry of that date in `_system/log.md`. The inbox source
  [capture-skill-pending-sources.md](https://github.com/systems42-org/systems42/blob/3e4d4b03c39732eee7b48ba0441c24e0cf95b307/sys42/spec/inbox/capture-skill-pending-sources.md) asks capture to check the inbox for
  overlapping sources first.
- **Human position, 2026-10-13.** The human and Peter Hruschka agree that IDs
  come with problems and are not actually needed. Obsidian does not require IDs:
  it only needs link targets (filenames) to be unique, otherwise links must be
  path-qualified. That keeps option 5 open alongside option 7.

**Options.**
1. **Renumber at merge, manually** (status quo) — no new machinery; error-prone, the collision is easy to miss because Git stays silent.
2. **Duplicate-ID check in CI / Inspect** — fail or flag when two files share a `TYPE-NNN`; catches collisions, doesn't prevent them. Combinable with any other option.
3. **Reserved ranges per branch or author** — e.g. each branch draws from its own block (ISS-100…, ISS-200…); no renumbering, but gaps and range bookkeeping.
4. **Placeholder IDs on branches, assigned at merge** — pages are created as e.g. `GLO-NEW-capture` and a script assigns real numbers when merging to `main`; clean sequence, requires tooling and rewrites links once.
5. **Non-sequential IDs** — slug-only, date-based or hash-based IDs; collisions practically impossible, but gives up the short, sortable `TYPE-NNN` form (an ADR-level change to the schema).
6. **Single writer** — captures happen only on `main`, one at a time; no collisions, but blocks parallel work.
7. **Block-scoped IDs for requirements** ([[SRC-008-backlog-structuring-requirements|SRC-008]]) — functional requirements and use cases are numbered per building block, `TYPE-BLOCK-NNN` (e.g. `FR-DASH-001`); all other types keep `TYPE-NNN`. Prevents collisions between branches on *different* building blocks, not on the same one (option 2 as safety net); captured as [[FR-020-block-scoped-requirement-ids|FR-020]] with [[FR-021-move-a-requirement-to-another-building-block|FR-021]]. Would not have prevented the 2026-10-13 collision, which hit project-wide types (SRC, GLO) and FRs before any building block existed.

Separately: decide whether the ghost references in the ADRs are retired (and their numbers reserved forever) or rewritten.

**Resolution.** Options 1 and 2, decided by the human on 2026-12-02. IDs
keep the form `TYPE-NNN`. The next number comes from `git log --all`, across
every branch of the local clone
([[DR-041-no-operations-log|DR-041]]). `metamodel-lint` fails when two pages
share an ID, so a collision shows before a merge and gets renumbered by hand.
The ghost numbers ISS-009 to ISS-016 cited by inherited decision records stay
retired: the rule takes the highest number used, so it never hands them out
again. Options 5 (no running numbers) and 7 (IDs per building block) are not
taken.
