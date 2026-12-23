---
id: FR-005
type: functional-requirement
title: Link a requirement to a building block
status: draft
created: 2026-10-13
updated: 2026-12-23
sources: ["[[SRC-007-team-meeting-2026-10-12]]", "[[SRC-008-backlog-structuring-requirements]]", "[[SRC-012-functional-requirement-level-and-notation]]", "[[SRC-013-implement-loop-definition]]", "[[SRC-014-dashboard-building-block]]", "[[SRC-015-dashboard-scope-and-traceability-review]]", "[[SRC-061-use-case-diagram-as-a-projection]]"]
related: ["[[STK-002-requirements-engineers]]", "[[STK-004-software-system-architects]]", "[[FR-007-record-the-level-1-building-block-view]]", "[[DT-006-building-block]]", "[[DT-010-scope-building-block]]", "[[CON-004-architecture-documented-with-arc42]]", "[[FR-029-implement-requirements]]"]
tags: [functional-requirement]
stereotype: agile
level: story
parent: ["[[FR-003-configurable-requirements-hierarchy]]", "[[FR-006-architecture-documentation-arc42]]"]
priority: Must
lane: backbone
order:
goal: ["[[GOAL-004-spec-and-code-in-sync]]", "[[GOAL-006-predictable-change-effort]]"]
---

# Link a requirement to a building block

## Story

> follows [[user-story-format]], [[INVEST]]

As a [[STK-004-software-system-architects|software architect]] I want **to record
which architecture building blocks a requirement concerns and which
requirements drive a building block**, so that **I can distinguish where a
requirement applies from the rationale a building block answers**.

**Acceptance criteria.** > follows [[acceptance-criteria]]
- Given a requirement that concerns the "Dashboard" building block, when I
  assign that block to the requirement, then the requirement records the
  `concerns` relationship and the Dashboard can list the assignment.
- Given a requirement that drives the "Dashboard" building block, when I add
  it to the block's `drivers:` list, then the relation reads `drives` from the
  requirement to the block and the requirement page shows the block as
  addressed by it.
- Given a requirement at any hierarchy level (e.g. an epic, a use case, an
  activity), when I link it, then the link works the same way at every level.
- Given a requirement linked to several building blocks, then all of them are
  shown.
- Given a use case, then its `use-case-scope:` names **exactly one**
  [[DT-010-scope-building-block|system under discussion]]: a building block
  at any level, or the context for a whole-system use case. These are alternative
  targets for one scope; further building blocks that take part in or realize
  it are additional links.
- Given two sea-level use cases, one scoped to [[CTX-001-systems42-scope|Systems42]]
  and one to [[BB-001-dashboard|the Dashboard]], then both are valid: scope and
  [[DT-009-goal-level|goal level]] are independent. The Dashboard is a top-level
  building block directly within the Systems42 context.

## Hierarchy

- **Parents:** [[FR-003-configurable-requirements-hierarchy|FR-003]] and
  [[FR-006-architecture-documentation-arc42|FR-006]] — one story serving both
  features (the backlog is a graph, [[DR-012-functional-requirement-stereotypes|DR-012]]).

> [!note] Open points
> - A building block is a cross-reference, never a hierarchy of its own
>   ([[SRC-008-backlog-structuring-requirements|SRC-008]]).
> - `concerns` is assignment/structure; `drives` is traceability. Both may link
>   the same requirement and block, but they make different statements
>   ([[SRC-012-functional-requirement-level-and-notation|SRC-012]]).
