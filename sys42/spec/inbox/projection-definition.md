---
title: Definition of projection
author: Gernot Starke
date: 2026-11-30
origin: Claude Code discussion on simplifying the metamodel
---

# Definition of projection

Source: Gernot Starke asked how the metamodel defines projections and what
they mean. This note proposes a plain definition and records an
inconsistency found on the way. It belongs with [[type-stereotype-and-plain-term]]
and [[lifecycle-definition]].

## Proposal: define projection

**Projection.** A view the dashboard computes from the pages: a diagram,
table, tree or list. A projection is never stored as a page and never drawn
or maintained by hand. It is rebuilt from the pages' frontmatter each time it
is shown, so it cannot fall out of step with them ("no drift by
construction", DR-018).

The rule behind it: store each fact once, on the pages, and derive every
picture from them. A goal stores only its `parent:`; the goal tree is drawn
from those links. The context diagram is projected from the external
interfaces and stakeholders, never drawn.

## The keys of a projection page

Each projection has a page in `_system/metamodel/projections/`.

| Key | Meaning | Goal tree example |
|---|---|---|
| `reads` | The types and fields the view is built from | goal: `stereotype`, `parent`, …; FR: `goal`, `level` |
| `output` | The kind of view it produces | `mermaid` |
| `stored` | Always `false`. A view that gets saved has become a type. | `false` |
| `implemented` | Where the dashboard shows it, or `none` | `/goals` |
| `anchor`, `decision` | The method it follows and the decision behind it | PAM, DR-016 |

`reads` is the key that matters. It declares what a view depends on, so the
lint can check that every field the view needs exists on that type. Without
it, renaming or removing a field could break a diagram unnoticed.

## The projections today

| Projection | Shows | Built from |
|---|---|---|
| goal-tree | Vision → objectives → epics | goal `parent`, FR `goal` |
| goal-coverage | Which goals have epics covering them | FR `goal` |
| story-map | Agile backlog as a story map (not yet in the dashboard) | FR `parent`, `order`, `release` |
| backlog-ranking | Ranked backlog (not yet in the dashboard) | FR fields |
| context-diagram | The system and its neighbours | context, external interfaces, stakeholders |
| terminology-graph | Domain terms and their links | domain terms |
| entity-diagram | The data model | structured domain terms (entity, value object, sum type) |
| bb-tree, whitebox | The building-block hierarchy, and the inside of one block | building block `parent`, `uses` |
| deployment-diagram | The infrastructure | deployment node `parent`, `hosts`, `connects` |
| sequence-diagram | One runtime scenario | runtime scenario `steps` |
| addressed-by, governed-by | Reverse links on detail pages: the blocks that answer a requirement, the concepts that govern a block | `drivers`, `applies-to`, read backwards |

The last two show a second use. A link is stored in one direction only: a
building block lists its `drivers`. The reverse reading, "this requirement is
addressed by these blocks", is a projection, not a field on the requirement.
In the metamodel this is a relation with `inverse_stored: false`.

## Open point: undeclared output values

`meta-metamodel.md` allows five `output` values: `mermaid`, `table`,
`nested-list`, `matrix`, `graph`. The projection pages also use `list`
(addressed-by, governed-by), `diagram` (whitebox) and `tree + diagram`
(bb-tree), which are not on that list. Options:

1. Add `list` and `diagram` to the allowed values, and split `tree + diagram`
   into a list of outputs.
2. Map the three onto the existing values (`list` → `nested-list`,
   `diagram` → `mermaid`).

Either way, the lint should check `output` against the allowed values.
