---
title: Use case diagram as a projection
author: Claude Code, at the request of Peter Gerstbach
date: 2026-12-23
origin: https://github.com/systems42-org/systems42-dashboard/issues/228
---

# Use case diagram as a projection

The first section is the issue, copied unchanged on 2026-12-23. It had no
comments. Claude Code wrote the rest as a proposal, with corrections and
answers from Peter Gerstbach. This file covers the method: what the diagram
means and which fields it reads. How the dashboard shows it is a separate
source in the systems42-dashboard repository.

## The issue (pgerstbach, 2026-11-30)

> Show a UML use case diagram, projected from the wiki and never drawn by hand: the system boundary, the use cases (functional requirements in use-case notation) and the actors (stakeholders) connected to them.
>
> - Define the projection in meta's metamodel (a new page next to the existing ones in [projections](https://github.com/systems42-org/meta/tree/main/_system/metamodel/projections)): which fields it reads, e.g. `level`, `parent` and the primary actor of a use case.
> - Render it in the dashboard, for example per sea-level goal or per kite-level use case.
>
> Source: team meeting Munich, 2026-11-30.

## Purpose

A reader sees in one picture who uses the system and for which goals, without
opening each use case. A requirements engineer uses it to spot missing actors
and missing use cases.

## What exists today

- A use case has one `primary-actor:` (a stakeholder), one
  `scope-building-block:` (a building block or the context page), a `level:`
  (kite, sea, fish) and `parent:`.
- Supporting actors are only links in the body text, to stakeholders or
  external interfaces. No field holds them.
- No field records UML `include`, `extend` or actor generalization.
- DR-018 lists the use case diagram as planned, with the outdated fields
  `UC.actor` and `UC.parent`.

## What the diagram shows

There is one diagram per scope: the whole system or one building block.

| UML element | Read from |
|---|---|
| System boundary | the scope field (see "Rename the scope field") |
| Use case | functional requirements with `stereotype: use-case` |
| Primary actor | `primary-actor:` |
| Supporting actor | a new field `supporting-actors:` |
| Line between actor and use case | the two actor fields |

- All sea-level and fish-level use cases of the scope are drawn. Level and
  scope are independent: a building block can have use cases on both levels.
- A kite is drawn only if no use case names it as `parent:`, so that it is not
  lost.
- `parent:` is not drawn as `include`. It means "coarser goal", not "always
  runs this use case".
- A use case without a primary actor is still drawn, without a line to one, so
  that the gap is visible.
- Deprecated use cases, and Agile and other functional requirements, are not
  drawn.

## New field for supporting actors

- `supporting-actors:` is a new optional field on the use-case stereotype: a
  list of links to stakeholders, external interfaces or building blocks.
- The diagram reads only this field, never the links in the body text.
- The template line in the body refers to the field, as it does for
  `primary-actor:`.
- Capture fills the field when it writes a use case, and when new content
  changes an existing one. Use cases that no capture touches stay as they are.
- The method uses the term "supporting actor": an actor outside the scope that
  provides a service to it in the use case. "Secondary actor" is a synonym.

## Building blocks as actors

The actor of a use case can be another building block, for example when one
component calls another. `primary-actor:` therefore allows a stakeholder or a
building block, still exactly one. `supporting-actors:` allows building blocks
too.

An actor stands outside the system boundary. A building block is therefore
never an actor of a use case whose scope is that block, a block inside it or a
block that contains it. A use case of the whole system has no building block as
actor. Inspect reports a use case that breaks this rule.

## Rename the scope field

`scope-building-block:` becomes `use-case-scope:`. The field may also link to
the context page when the use case covers the whole system, so the present
name is misleading. The relation page and the domain term DT-010 are renamed
with it. The meaning and the allowed targets do not change.

The rename is breaking: the metamodel version goes up, and a migration step
renames the field on existing use cases. The new field, the wider
`primary-actor:` and the new projection belong in the same step.

## Other changes to the method

- A new page `projection.use-case-diagram.md` names the types and fields the
  projection reads.
- The use case diagram joins the projections that a hand-written diagram page
  must not duplicate.
- The row in DR-018 names the current fields.

## Out of scope

- `include`, `extend` and actor generalization.
- Flows inside a use case.

## Open question

An external system can also start a use case, for example a payment provider
that reports a failed payment. Should `primary-actor:` allow external
interfaces too? Proposed: yes, so that both actor fields allow the same three
types.
