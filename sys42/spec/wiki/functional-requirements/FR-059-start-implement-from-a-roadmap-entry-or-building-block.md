---
id: FR-059
type: functional-requirement
title: Start Implement from a roadmap entry or building block
status: draft
created: 2026-12-12
updated: 2026-12-13
sources: ["[[SRC-053-start-implement-from-a-roadmap-entry-or-building-block]]"]
related: ["[[FR-029-implement-requirements]]", "[[FR-030-approve-and-build-a-requirement-slice]]", "[[FR-048-record-roadmap-entries]]", "[[FR-005-link-a-requirement-to-a-building-block]]", "[[DT-021-implement-loop]]", "[[ACT-004-implement]]", "[[ISS-026-do-we-need-both-links-between-requirements-and-building-bloc]]"]
tags: [functional-requirement]
stereotype: agile
level: story
parent: ["[[FR-029-implement-requirements]]"]
building-blocks: ["[[BB-006-loop-skills]]"]
priority: Should
lane: backbone
order:
goal: ["[[GOAL-004-spec-and-code-in-sync]]", "[[GOAL-007-faster-product-delivery-with-ai]]"]
delivery: implemented
delivery-checked: 2026-12-13T10:37:41+01:00
---

# Start Implement from a roadmap entry or building block

## Story

As a [[STK-002-requirements-engineers|requirements engineer]] I want **to start Implement from a roadmap entry or a building block**, so that **I begin from what I am planning or changing and see which requirements belong to it**.

**Acceptance criteria.** > follows [[acceptance-criteria]]

- **Given** a roadmap entry, **when** I start Implement from it, **then** the agent proposes all requirements that hang on it, including their children.
- **Given** a building block, **when** I start Implement from it, **then** the agent proposes all requirements that refer to it through `building-blocks:` or, for a use case, `scope-building-block:` on the requirement, or through `drivers:` on the block, on this block or on a block below it, including their children.
- **Given** a roadmap entry that points to a building block, **then** the same rule applies as when I start from that block.
- **Given** a release entry that assigns one use-case slice, **then** the agent proposes only that slice, unless the entry also includes the requirement whole, for example through its parent.
- **Given** a requirement in the proposal that an open Issue blocks, **then** the agent names it, routes it to [[ACT-003-resolve|Resolve]] and removes it from the scope after I confirm; the rest goes on.
- **Given** a proposal, **then** it holds only directly implementable requirements and use-case slices that are not yet implemented (no delivery status, `partial` or `outdated`). Implemented ones are listed as done, and `deprecated` pages are never proposed.
- **Given** a proposal, **then** it shows for each requirement through which link it was found and its `status`. A `draft` or `review` status does not exclude it.
- **Given** a proposal, **when** I confirm it, **then** I can have removed requirements from it first, and the confirmed requirements are delivered in one run with one plan, one branch and one pull request. Criteria and delivery status stay per requirement.
- **Given** the links yield too few candidates to define what to build, **then** the agent asks me to clarify the intended scope.
- No deliverable changes before I have confirmed the scope and approved the plan.

## Hierarchy

- **Parent:** [[FR-029-implement-requirements|FR-029]].
- **Children:** none.

Candidates come from the links of [[FR-048-record-roadmap-entries|roadmap entries]] and [[FR-005-link-a-requirement-to-a-building-block|building blocks]].

> [!note] Open points
> - Whether both links between requirements and building blocks stay: [[ISS-026-do-we-need-both-links-between-requirements-and-building-bloc]].
