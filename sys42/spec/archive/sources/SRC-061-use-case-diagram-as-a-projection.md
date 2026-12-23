---
id: SRC-061
type: source
title: Use case diagram as a projection
status: captured
created: 2026-12-23
updated: 2026-12-23
tags: [source]
source-type: document
origin: archive/captured/use-case-diagram-projection.md
captured: 2026-12-23
sha256: d9f0eeca57b96e14fb686b82b321d59c3e6b573360472e01f3f051995e7de1cb
captured-pages: ["[[FR-068-name-the-actors-and-the-scope-of-a-use-case-in-fields]]", "[[FR-069-see-who-uses-a-system-and-for-what-in-a-use-case-diagram]]", "[[FR-005-link-a-requirement-to-a-building-block]]", "[[DT-010-scope-building-block]]", "[[DT-040-primary-actor]]", "[[DT-041-supporting-actor]]"]
---

# Use case diagram as a projection

GitHub issue [systems42-dashboard#228](https://github.com/systems42-org/systems42-dashboard/issues/228) with a proposal for the method: what a computed use case diagram shows and which fields it reads.

## Decisions in the opening round

- The primary actor of a use case may also be an external interface. Both actor fields allow the same three types: stakeholder, external interface and building block.
- A kite is left out of a diagram only where a use case below it is shown in the same diagram. This replaces the rule in the source, which would drop a kite whose children all have another scope.
- A kite normally has the whole system as its scope. This is guidance in the writing guide, not a rule, because a building block in a very large specification can have several user goals of its own.
- Two new stories under [[FR-023-requirements-schemas|FR-023]], both Should: [[FR-068-name-the-actors-and-the-scope-of-a-use-case-in-fields|FR-068]] for the fields with the rename, [[FR-069-see-who-uses-a-system-and-for-what-in-a-use-case-diagram|FR-069]] for the diagram. The rename gets no story of its own. [[FR-024-write-requirements-as-cockburn-style-use-cases|FR-024]] and [[FR-043-capture-a-source|FR-043]] stay as they are.

## Closing round

1. **Glossary terms for actors.** Add [[DT-040-primary-actor|Primary actor]] and [[DT-041-supporting-actor|Supporting actor]], with "secondary actor" as an alias of the second.
2. **The table of planned projections names former fields.** The table in [[DR-018-projections-from-typed-edges|DR-018]] changes in the pull request that builds [[FR-069-see-who-uses-a-system-and-for-what-in-a-use-case-diagram|FR-069]].
3. **Pages that use the former name of the scope field.** [[FR-059-start-implement-from-a-roadmap-entry-or-building-block|FR-059]] and [[ISS-026-do-we-need-both-links-between-requirements-and-building-bloc|ISS-026]] change together with the rename. The Issue stays open.
4. **Goal of the two stories.** [[GOAL-002-reliable-specifications-faster|GOAL-002]], for both.
