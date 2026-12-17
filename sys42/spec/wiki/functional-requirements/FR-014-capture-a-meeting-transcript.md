---
id: FR-014
type: functional-requirement
title: Capture a meeting transcript
status: draft
created: 2026-10-13
updated: 2026-12-17
sources: ["[[SRC-007-team-meeting-2026-10-12]]"]
related: ["[[DT-003-capture]]", "[[ACT-001-capture]]", "[[STK-001-business-analysts]]"]
tags: [functional-requirement]
stereotype: agile
level: story
parent: ["[[FR-043-capture-a-source]]"]
priority: Should
lane: backbone
order:
goal: ["[[GOAL-003-current-spec-at-near-zero-maintenance]]"]
delivery: implemented
delivery-checked: 2026-12-17T16:24:37+01:00
---

# Capture a meeting transcript

## Story

> follows [[user-story-format]], [[INVEST]]

As a [[STK-001-business-analysts|business analyst]] I want **to capture a meeting
transcript or meeting minutes**, so that **decisions, requirements and open
points from the meeting reach the spec without me rewriting them**.

**Acceptance criteria.** > follows [[acceptance-criteria]]
- Given a meeting transcript in the `raw/` inbox, when I capture it, then
  decisions, new requirements and open points are each filed as such.
- Given the meeting only floated an idea, then it is recorded as an idea (e.g.
  on an Issue), not as an agreed requirement.
- Given the minutes rate priorities in their own scale, then the human is asked
  how it maps to [[MoSCoW]] before pages are written.

## Hierarchy

- **Parent:** [[FR-043-capture-a-source|FR-043]].
