---
id: FR-068
type: functional-requirement
title: Name the actors and the scope of a use case in fields
status: draft
created: 2026-12-23
updated: 2026-12-24
sources: ["[[SRC-061-use-case-diagram-as-a-projection]]"]
related: ["[[DT-040-primary-actor]]", "[[DT-041-supporting-actor]]", "[[DT-010-scope-building-block]]", "[[FR-005-link-a-requirement-to-a-building-block]]", "[[FR-024-write-requirements-as-cockburn-style-use-cases]]", "[[FR-066-migrate-project-files-when-the-metamodel-changes]]", "[[STK-002-requirements-engineers]]"]
tags: [functional-requirement]
stereotype: agile
level: story
parent: ["[[FR-023-requirements-schemas]]"]
building-blocks: ["[[BB-002-metamodel]]", "[[BB-006-loop-skills]]"]
priority: Should
lane: backbone
order:
goal: ["[[GOAL-002-reliable-specifications-faster]]"]
delivery: implemented
delivery-checked: 2026-12-24T14:30:57+01:00
---

# Name the actors and the scope of a use case in fields

## Story

> follows [[user-story-format]], [[INVEST]]

As a [[STK-002-requirements-engineers|requirements engineer]] I want **every actor and the scope of a use case recorded in fields, not only in its text**, so that **a view or a check can read who takes part in the use case and where its boundary is**.

**Acceptance criteria.**

> follows [[acceptance-criteria]]

- **Given** a use case, **then** `primary-actor:` names exactly one [[DT-040-primary-actor|primary actor]]: a stakeholder, external interface or building block ([[SRC-061-use-case-diagram-as-a-projection#Decisions in the opening round|decision]]).
- **Given** a use case that other actors support, **then** the optional field `supporting-actors:` lists them. Each [[DT-041-supporting-actor|supporting actor]] is a stakeholder, an external interface or a building block.
- **Given** a use case, **then** `use-case-scope:` names its one [[DT-010-scope-building-block|scope]], a building block or the context.
- **Given** a building block named as an actor, **when** it is the scope of the use case, lies inside the scope or contains it, **then** Inspect reports the use case, because an actor stands outside the boundary.
- **Given** the page of a use case, **then** its text refers to `supporting-actors:` instead of listing the supporting actors again, as it does for `primary-actor:`.
- **Given** a use case that Capture writes or changes, **then** Capture records in the two actor fields every actor that the source or the text of the page names as taking part in this use case. Use cases that no capture touches stay as they are.
- **Given** a use case, **when** a step or an extension links an actor that neither actor field names, **then** the lint reports it. Such an actor is a stakeholder, an external interface or, if the scope is a building block, a building block outside it. Deprecated use cases are not reported.
- **Given** a use case whose text names a supporting actor that the field `supporting-actors:` does not list, or whose field lists a supporting actor that acts in no step, **when** I run Inspect, **then** it reports the use case and proposes the change, and I confirm it.
- **Given** a project whose use cases still carry `scope-building-block:`, **when** I run `update`, **then** a migration step renames the field to `use-case-scope:` and keeps its value ([[FR-066-migrate-project-files-when-the-metamodel-changes|FR-066]]).
- **Given** the metamodel version that renames the scope field, **then** it also contains `supporting-actors:`, the wider `primary-actor:` and the projection of [[FR-069-see-who-uses-a-system-and-for-what-in-a-use-case-diagram|FR-069]].
- **Given** the writing guide for use cases, **then** it says that a kite normally has the whole system as its scope, and a building block only if that block has several user goals of its own. No check reports a kite on a building block ([[SRC-061-use-case-diagram-as-a-projection#Decisions in the opening round|decision]]).

## Hierarchy

- **Parent:** see `parent:`.

> [!note] Open points
> None.
