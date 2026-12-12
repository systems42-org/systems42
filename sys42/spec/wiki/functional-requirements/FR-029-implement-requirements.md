---
id: FR-029
type: functional-requirement
title: Implement requirements
status: draft
created: 2026-10-27
updated: 2026-12-12
sources: ["[[SRC-013-implement-loop-definition]]", "[[SRC-053-start-implement-from-a-roadmap-entry-or-building-block]]"]
related: ["[[DT-021-implement-loop]]", "[[DT-022-delivery-status]]", "[[ACT-004-implement]]", "[[FR-003-configurable-requirements-hierarchy]]", "[[FR-005-link-a-requirement-to-a-building-block]]", "[[FR-007-record-the-level-1-building-block-view]]", "[[FR-010-requirements-dashboard]]", "[[FR-016-spec-inspection]]", "[[FR-023-requirements-schemas]]", "[[FR-024-write-requirements-as-cockburn-style-use-cases]]", "[[GOAL-004-spec-and-code-in-sync]]", "[[GOAL-007-faster-product-delivery-with-ai]]", "[[CON-001-human-decides-agent-proposes]]", "[[CON-003-systems42-is-built-with-systems42]]", "[[FR-035-recover-requirements-and-architecture-from-existing-code]]", "[[FR-039-verify-the-delivery-of-a-story-that-is-already-built]]", "[[FR-059-start-implement-from-a-roadmap-entry-or-building-block]]"]
tags: [functional-requirement]
stereotype: agile
level: feature
parent: []
priority: Should
lane: backbone
order:
goal: ["[[GOAL-004-spec-and-code-in-sync]]", "[[GOAL-007-faster-product-delivery-with-ai]]"]
---

# Implement requirements

## Story

As a [[STK-002-requirements-engineers|requirements engineer]] I want **an AI agent to implement a selected requirement through an approved, traceable loop**, so that **the delivered product can be checked against the specification and its implementation status stays visible**.

**PROBLEM / GOAL**

[[DT-003-capture|Capture]], [[DT-004-inspect|Inspect]] and [[DT-020-resolve|Resolve]] maintain the specification, but they do not turn a requirement into a deliverable. Notes and tags on a requirement do not reliably show which version was checked or what evidence supports the claim.

**Success metric(s).** Share of Implement PRs that contain an approved plan and criterion-by-criterion results with evidence; target 100% (the proposal requires this for every Implement PR). Baseline is not yet measured.

**Scope.** in: human-selected, directly implementable functional requirements and use-case slices, also found from a roadmap entry or building block; readiness, approved plan, branch implementation, criterion-level evidence, delivery status, Git-based drift detection, warnings from Capture and Resolve, and dashboard visibility ([systems42-dashboard FR-048](https://github.com/systems42-org/systems42-dashboard/blob/main/sys42/spec/wiki/functional-requirements/FR-048-show-the-delivery-status-of-a-requirement.md)). · out: non-Git operation, per-criterion snapshots or fingerprints, change records in the vault, automatic tests on every merge, independent verification, and GitHub Actions automation.

## Hierarchy

- **Parent:** none.
- **Children:** [[FR-030-approve-and-build-a-requirement-slice|FR-030]], [[FR-031-track-requirement-delivery|FR-031]], [[FR-032-detect-requirement-drift|FR-032]], [[FR-033-warn-on-changes-to-delivered-requirements|FR-033]], [[FR-039-verify-the-delivery-of-a-story-that-is-already-built|FR-039]], [[FR-054-name-the-code-repository-of-a-delivery|FR-054]], [[FR-059-start-implement-from-a-roadmap-entry-or-building-block|FR-059]].

> [!note] Open points
> - The success measure's baseline has not yet been measured.
> - Revisit the full design when a real Implement run needs acceptance-criterion-level tracking beyond the page-level status.
