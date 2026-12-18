---
id: FR-010
type: functional-requirement
title: Browse the wiki in a dashboard
aliases: ["Requirements dashboard"]
status: draft
created: 2026-10-13
updated: 2026-12-18
sources: ["[[SRC-007-team-meeting-2026-10-12]]", "[[SRC-014-dashboard-building-block]]", "[[SRC-036-dashboard-requirements-one-home]]", "[[SRC-055-starter-kit-releases-installation-and-platform-support]]"]
related: ["[[DT-002-starter-kit]]", "[[STK-001-business-analysts]]", "[[STK-007-subject-matter-experts]]", "[[STK-009-workshop-facilitator]]", "[[FR-029-implement-requirements]]"]
tags: [functional-requirement]
stereotype: agile
level: feature
building-blocks: ["[[BB-001-dashboard]]"]
parent: []
priority: Must
lane: display
order:
goal: ["[[GOAL-005-fast-adoption]]", "[[GOAL-002-reliable-specifications-faster]]"]
---

# Browse the wiki in a dashboard

## Story

As a [[STK-007-subject-matter-experts|subject matter expert]] without Obsidian I
want **a readable, browsable view of the wiki**, so that **I can review and
discuss its content without knowing the vault's file structure**.

**PROBLEM / GOAL**

The dashboard is part of the shipped [[DT-002-starter-kit|Starter Kit]] and
exists. Its requirements, quality requirements and decisions live in the
[systems42-dashboard](https://github.com/systems42-org/systems42-dashboard) repository, which holds the
dashboard's code too ([the functional requirements](https://github.com/systems42-org/systems42-dashboard/tree/main/sys42/spec/wiki/functional-requirements)).
This feature is the product-level statement in the Systems42 wiki: the
reason the dashboard is part of the method, and the driver of
[[BB-001-dashboard]].

**Success metric(s).** A reviewer finds a given requirement and its context
without opening a markdown file.

**Scope.** in: startup from an installed Starter Kit, what the dashboard shows, how it shows hierarchies, how it
filters noise. · out: editing requirements in the dashboard.

## Hierarchy

- **Parent:** none.
- **Children:** [[FR-065-start-the-dashboard-tested-with-the-starter-kit]]. The dashboard's own requirements are in
  [systems42-dashboard](https://github.com/systems42-org/systems42-dashboard/tree/main/sys42/spec/wiki/functional-requirements).
