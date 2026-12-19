---
id: FR-035
type: functional-requirement
title: Recover requirements and architecture from existing code
status: draft
created: 2026-11-21
updated: 2026-12-19
sources: ["[[SRC-037-recover-loop-definition]]"]
related: ["[[DT-025-recover-loop]]", "[[DT-026-abstraction]]", "[[ACT-005-recover]]", "[[FR-029-implement-requirements]]", "[[CON-001-human-decides-agent-proposes]]", "[[STK-002-requirements-engineers]]", "[[STK-004-software-system-architects]]", "[[FR-038-answer-recovery-gaps-in-a-closing-round]]", "[[FR-036-recover-a-scope-into-a-recovery-report]]"]
tags: [functional-requirement]
stereotype: agile
level: feature
parent: []
building-blocks: []
priority: Should
lane: backbone
order: 
goal: ["[[GOAL-004-spec-and-code-in-sync]]", "[[GOAL-006-predictable-change-effort]]"]
delivery:
delivery-checked:
---

# Recover requirements and architecture from existing code

## Story

> follows [[user-story-format]]

As a [[STK-002-requirements-engineers|requirements engineer]] or [[STK-004-software-system-architects|software architect]] I want **an AI agent to derive abstractions of an existing codebase, top-down and to a limited depth, and to ask me what the code cannot tell**, so that **an existing product gets a specification I can trust without the wiki repeating its code**.

**PROBLEM / GOAL**

Systems42 assumes the specification comes first. Many products already have code but no specification, or a specification that has drifted from the code. Reading the code by hand is slow; letting an agent turn it into requirements invites two failures. At the top, code says nothing about goals, stakeholders or rationale, so derived content there is invented. At the bottom, code says everything, so derived stories and criteria only restate it, flood the wiki and repeat the same misunderstanding in criteria and tests (circular evidence).

The [[DT-025-recover-loop|Recover loop]] addresses both: it writes [[DT-026-abstraction|abstractions]], not copies; it works from the top down to a depth limit; and what it cannot back up becomes a question for the human, not content. Its output is a source for [[DT-003-capture|Capture]], never wiki pages.

Recover serves [[GOAL-004-spec-and-code-in-sync|GOAL-004]] by bringing existing code into the specification once and deliberately, so that intent no longer has to be re-engineered from code again and again. It serves [[GOAL-006-predictable-change-effort|GOAL-006]] because a change to a long-lived product can only be estimated against a specification that exists.

**Success metric(s).** > follows [[PAM]]
A run is worth it when, judged by the human after the closing round:
- the report holds knowledge the code could not show, given by the human in the closing round;
- it fills gaps that the existing wiki pages expose;
- the human has learned something about the system and understands it better.

Agreement alone is not a measure: a run the human only nods through may simply be a good run, but it is a warning sign. The questions should make the human think. Baseline and target are not yet set.

**Scope.** in: one human-named scope per run; top-down recovery to level 1 (context, external interfaces, constraints, level-1 building blocks, features); one level deeper for a named feature or block; evidence labels; at least one observed check per constraint touched; resolving requirement IDs cited in code; a closing round whose answers go into the report; the report in the inbox. · out: writing wiki pages directly; deriving goals, stakeholders or decision records; stories for a whole scope; setting delivery status (that is [[FR-029-implement-requirements|Implement]]); a repeated Inspect check of IDs cited in code.

## Hierarchy

- **Parent:** none.
- **Children:** [[FR-036-recover-a-scope-into-a-recovery-report|FR-036]], [[FR-038-answer-recovery-gaps-in-a-closing-round|FR-038]].

> [!note] Open points
> - The success metric has no baseline or target yet.
