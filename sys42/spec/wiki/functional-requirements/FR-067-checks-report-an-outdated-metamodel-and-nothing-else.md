---
id: FR-067
type: functional-requirement
title: Checks report an outdated metamodel and nothing else
status: draft
created: 2026-12-19
updated: 2026-12-19
sources: ["[[SRC-056-frozen-migration-steps-per-metamodel-version]]"]
related: ["[[FR-041-check-the-metamodel-for-consistency]]", "[[FR-066-migrate-project-files-when-the-metamodel-changes]]", "[[DR-053-ship-project-changing-metamodel-changes-as-frozen-migration]]"]
tags: [functional-requirement]
stereotype: agile
level: story
parent: ["[[FR-040-evolve-the-method]]"]
building-blocks: ["[[BB-003-metamodel-check]]"]
priority: Should
lane: backbone
order:
goal: []
delivery:
delivery-checked:
---

# Checks report an outdated metamodel and nothing else

## Story

> follows [[user-story-format]]

As a [[STK-008-founders-and-maintainers|maintainer]] I want **the checks to know only the current [[DT-027-metamodel|metamodel]] version**, so that **knowledge of old names lives only in the frozen migration steps and the checks stop accumulating hints that go stale**.

**Acceptance criteria.** > follows [[acceptance-criteria]]

- **Given** a project whose metamodel version is older than the method's, **when** the metamodel lint runs, **then** it reports the project's and the current version, says to run `update` first, and checks nothing else.
- **Given** a project at the current version that still uses a name from an earlier version, **when** the metamodel lint runs, **then** it reports the ordinary error for an unknown name, without a migration hint. Old names are known only to the migration steps ([[DR-053-ship-project-changing-metamodel-changes-as-frozen-migration|DR-053]]).

## Hierarchy

- **Parent:** [[FR-040-evolve-the-method]].

> [!note] Open points
> None.
