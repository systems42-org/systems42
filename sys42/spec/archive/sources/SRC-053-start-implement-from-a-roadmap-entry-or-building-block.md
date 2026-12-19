---
id: SRC-053
type: source
title: Start Implement from a roadmap entry or building block
status: captured
created: 2026-12-12
updated: 2026-12-12
tags: [source]
source-type: document
origin: archive/captured/start-implement-from-roadmap-or-building-block.md
captured: 2026-12-12
sha256: dfb356ea3e51b8147545441de9fe80ad7ac9984252b7136095ac7d5b75d3d7d3
captured-pages: ["[[FR-059-start-implement-from-a-roadmap-entry-or-building-block]]", "[[ISS-026-do-we-need-both-links-between-requirements-and-building-bloc]]", "[[FR-029-implement-requirements]]", "[[DT-021-implement-loop]]", "[[ACT-004-implement]]"]
---

# Start Implement from a roadmap entry or building block

Note on starting Implement from a roadmap entry or a building block and proposing what to build from its links.

## Closing round
1. Which priority has the story? → Should, as [[FR-029-implement-requirements]] ([[FR-059-start-implement-from-a-roadmap-entry-or-building-block]]).
2. Which role does the story name? → Requirements engineer.
3. Does `scope-building-block:` of a use case count when starting from a building block? → Yes, and the Issue mentions it ([[FR-059-start-implement-from-a-roadmap-entry-or-building-block]], [[ISS-026-do-we-need-both-links-between-requirements-and-building-bloc]]).
4. What is proposed for a roadmap entry that points to a building block or to a slice? → For a block, the same rule as when starting from it. For a release that assigns one use-case slice, only that slice ([[FR-059-start-implement-from-a-roadmap-entry-or-building-block]]).
5. What happens when an open Issue blocks one requirement in the scope? → The agent names it and removes it after the human confirms; the rest goes on ([[FR-059-start-implement-from-a-roadmap-entry-or-building-block]]).
6. Must a requirement have a certain status to be proposed? → No. The proposal shows the status, and a `deprecated` page is never proposed ([[FR-059-start-implement-from-a-roadmap-entry-or-building-block]]).

## Decisions in the opening round
- One run delivers all selected requirements together.
- From a roadmap entry: all requirements that hang on it, including their children.
- From a building block: all requirements that refer to it and are not yet implemented.
- Both links between a requirement and a building block count; whether both are needed is [[ISS-026-do-we-need-both-links-between-requirements-and-building-bloc]].
