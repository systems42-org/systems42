---
id: ISS-026
type: issue
title: Do we need both links between requirements and building blocks
status: open
created: 2026-12-12
updated: 2026-12-12
sources: ["[[SRC-053-start-implement-from-a-roadmap-entry-or-building-block]]"]
related: ["[[FR-059-start-implement-from-a-roadmap-entry-or-building-block]]", "[[FR-005-link-a-requirement-to-a-building-block]]", "[[DT-006-building-block]]", "[[BB-006-loop-skills]]"]
tags: [issue]
severity: minor
kind: question
category: requirements
raised-by: agent
owner:
resolved: null
---

# Do we need both links between requirements and building blocks

**What's unresolved.** A requirement names building blocks in `building-blocks:`, and a building block names requirements in `drivers:`. A use case also names one block in `scope-building-block:`. Do we need all of them, and should the first two mirror each other?

**Affects.** [[FR-005-link-a-requirement-to-a-building-block|FR-005]], [[FR-059-start-implement-from-a-roadmap-entry-or-building-block|FR-059]], which reads both, and the relations [concerns](https://github.com/systems42-org/systems42/blob/main/sys42/method/metamodel/relations/relation.concerns.md) and [drivers](https://github.com/systems42-org/systems42/blob/main/sys42/method/metamodel/relations/relation.drivers.md).

**Context / evidence.** By design the two are not symmetric: `building-blocks:` is assignment ("this requirement concerns that block"), `drivers:` is rationale ("this block answers that requirement"). Both may connect the same pair ([[SRC-012-functional-requirement-level-and-notation|SRC-012]]). `drivers:` also links goals, quality requirements and constraints.

The third link, `scope-building-block:`, names the system a use case is written for ([[FR-005-link-a-requirement-to-a-building-block|FR-005]]). [[FR-059-start-implement-from-a-roadmap-entry-or-building-block|FR-059]] counts it too.

In practice the two are not kept in step. For functional requirements, this wiki has 5 pairs with both links, 8 with `building-blocks:` only and none with `drivers:` only. The dashboard's wiki has 3 pairs with both, 7 with `building-blocks:` only and 22 with `drivers:` only.

**Options.**
1. Keep both, with their two meanings. Nothing mirrors them; whoever reads "all requirements of a block" reads both.
2. Keep both and let Inspect report a pair that has only one of them. The human decides for each whether the other is missing.
3. Keep one link for functional requirements and project the other direction. This gives up the difference between assignment and rationale and changes FR-005.

**Resolution.**
