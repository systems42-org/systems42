---
id: FR-036
type: functional-requirement
title: Recover a scope into a recovery report
status: draft
created: 2026-11-21
updated: 2026-12-19
sources: ["[[SRC-037-recover-loop-definition]]"]
related: ["[[FR-035-recover-requirements-and-architecture-from-existing-code]]", "[[ACT-005-recover]]", "[[DT-026-abstraction]]", "[[STK-002-requirements-engineers]]", "[[STK-004-software-system-architects]]", "[[FR-038-answer-recovery-gaps-in-a-closing-round]]"]
tags: [functional-requirement]
stereotype: agile
level: story
parent: ["[[FR-035-recover-requirements-and-architecture-from-existing-code]]"]
building-blocks: []
priority: Should
lane: backbone
order: 1
goal: ["[[GOAL-004-spec-and-code-in-sync]]", "[[GOAL-006-predictable-change-effort]]"]
delivery: implemented
delivery-checked: 2026-12-19T18:33:46+01:00
---

# Recover a scope into a recovery report

## Story

> follows [[user-story-format]], [[INVEST]]

As a [[STK-002-requirements-engineers|requirements engineer]] or [[STK-004-software-system-architects|software architect]] I want **an agent to recover a code scope I name from the top down to a limited depth and report abstractions, evidence and gaps**, so that **I see what the code implies for the specification before anything enters the wiki**.

**Acceptance criteria.** > follows [[acceptance-criteria]]
- **Given** a scope named by the human, **when** the run starts, **then** the agent reads what the wiki already holds for it and records the code revision the report is based on.
- **Given** the scope is a Git repository with a reachable default branch, **when** the agent pins the revision, **then** it compares the revision with the default branch and, if the revision is behind, tells the human how many commits it is behind and how many of them touch the scope, and asks whether to update or stay before reading the code. The report's scope section states the result and the human's choice. **When** no default branch can be compared, **then** the agent goes on and the report says "not compared" and why (human, 2026-11-25).
- **Given** no depth is named, **when** the agent works through the scope, **then** it covers context, external interfaces, constraints, level-1 building blocks and features, in that order, and goes no deeper.
- **Given** the human names one feature or building block for more depth, **when** the agent works through the scope, **then** it goes exactly one level further for that element only; a request for more depth across the whole scope is declined with a request to name one element.
- **Given** the code cannot settle how a building block divides into level-2 blocks, **when** the agent reports it, **then** it is a gap, not a proposed split.
- **Given** code that suggests a goal, stakeholder or decision rationale, **when** the agent reports it, **then** it is a question for the human, never a derived finding.
- **Given** a finding, **when** it is written, **then** it is an [[DT-026-abstraction|abstraction]] that passes the term's tests; code names appear only as evidence.
- **Given** a finding, **when** it is written, **then** it carries one evidence label: observed (a check ran), read (inferred from the code) or assumed.
- **Given** a constraint the run touches, **when** the report is complete, **then** at least one observed check supports or refutes it, or the report says why none could run.
- **Given** requirement IDs cited in the code or in documentation written alongside it, **when** the agent resolves them, **then** the report lists each wrong, foreign and dangling reference, and treats such documentation as a trace claim, not as independent evidence.
- **Given** the findings, **when** the agent compares them with the wiki, **then** each is classified as covered, missing or in conflict, and a conflict is reported for a human decision.
- **Given** a feature the code shows as built, **when** no story under it records a delivery state, **then** the report lists the feature as a candidate for a verify run of Implement; the agent sets no delivery state itself.
- **Given** the run ends, **when** the report is written, **then** it lands in the inbox with frontmatter naming the agent as author, the repository, the revision, the scope and the depth reached, and no wiki page has changed.

## Hierarchy

- **Parent:** [[FR-035-recover-requirements-and-architecture-from-existing-code|FR-035]].
