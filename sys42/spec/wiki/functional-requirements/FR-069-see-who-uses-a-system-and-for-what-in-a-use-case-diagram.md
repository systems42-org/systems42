---
id: FR-069
type: functional-requirement
title: See who uses a system, and for what, in a use case diagram
status: draft
created: 2026-12-23
updated: 2026-12-23
sources: ["[[SRC-061-use-case-diagram-as-a-projection]]"]
related: ["[[FR-068-name-the-actors-and-the-scope-of-a-use-case-in-fields]]", "[[DT-034-projection]]", "[[DT-009-goal-level]]", "[[DT-010-scope-building-block]]", "[[DR-018-projections-from-typed-edges]]", "[[STK-002-requirements-engineers]]"]
tags: [functional-requirement]
stereotype: agile
level: story
parent: ["[[FR-023-requirements-schemas]]"]
building-blocks: ["[[BB-002-metamodel]]"]
priority: Should
lane: backbone
order:
goal: ["[[GOAL-002-reliable-specifications-faster]]"]
delivery:
delivery-checked:
---

# See who uses a system, and for what, in a use case diagram

## Story

> follows [[user-story-format]], [[INVEST]]

As a [[STK-002-requirements-engineers|requirements engineer]] I want **a UML use case diagram computed from the use case pages**, so that **I see in one picture who uses the system and for which goals, and notice missing actors and use cases**.

The method defines the diagram as a [[DT-034-projection|projection]]. The dashboard's own specification says where it appears and how it looks ([systems42-dashboard#228](https://github.com/systems42-org/systems42-dashboard/issues/228)).

**Acceptance criteria.**

> follows [[acceptance-criteria]]

- **Given** use cases with different [[DT-010-scope-building-block|scopes]], **then** there is one diagram per scope, with the scope as the system boundary.
- **Given** a sea-level or fish-level use case, **then** the diagram of its scope shows it.
- **Given** a kite, **then** the diagram of its scope shows it, unless a use case below it is shown in the same diagram ([[SRC-061-use-case-diagram-as-a-projection#Decisions in the opening round|decision]]).
- **Given** any use case that a diagram shows, **then** it stands inside the boundary, each actor in its actor fields stands outside, and a line connects each of these actors to it.
- **Given** a use case without a primary actor, **then** the diagram still shows it, without a line to a primary actor.
- **Given** a deprecated use case or a requirement with another stereotype, **then** no diagram shows it.
- **Given** a supporting actor that a use case names only in its text, **then** the diagram draws no line between the two. It reads the actors only from the fields of [[FR-068-name-the-actors-and-the-scope-of-a-use-case-in-fields|FR-068]].
- **Given** a stored diagram page, **then** the method forbids it to draw what the use case diagram already shows.

**Scope.** out: `include`, `extend` and actor generalization, and the flow inside a use case. A `parent:` link is not drawn as `include`: it means "coarser goal", not "always runs this use case".

## Hierarchy

- **Parent:** see `parent:`.

> [!note] Open points
> - The table in [[DR-018-projections-from-typed-edges|DR-018]] lists the use case diagram as planned, with the former fields `UC.actor` and `UC.parent`. It changes in the pull request that builds this story.
