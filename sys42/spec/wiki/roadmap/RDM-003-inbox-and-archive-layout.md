---
id: RDM-003
type: roadmap-entry
title: Inbox and archive layout
status: draft
created: 2026-12-19
updated: 2026-12-23
sources: ["[[SRC-057-cohesion-issue-with-two-directories-captured-and-sources]]"]
related: ["[[RDM-001-first-starter-kit-release]]", "[[DR-054-the-inbox-holds-pending-sources-the-archive-holds-captured-o]]", "[[RDM-002-starter-kit-update]]", "[[DR-053-ship-project-changing-metamodel-changes-as-frozen-migration]]"]
tags: [roadmap-entry]
kind: deliverable
release-key:
target-date:
responsible: "[[STK-008-founders-and-maintainers]]"
targets:
  - to: "[[BB-001-dashboard]]"
  - to: "[[BB-002-metamodel]]"
  - to: "[[BB-004-product-export-and-sync]]"
  - to: "[[BB-006-loop-skills]]"
uses: []
---

# Inbox and archive layout

**Deliverable.** Every specification wiki uses the layout of [[DR-054-the-inbox-holds-pending-sources-the-archive-holds-captured-o|DR-054]]: `inbox/` for pending sources, `archive/` for captured originals and source records. The method ships it as metamodel 9, with one migration step that moves an existing project from 0.8. The [[RDM-001-first-starter-kit-release|first Starter Kit release]] ships this layout, so this entry comes before it.

**Order.**

1. A dashboard release reads both layouts.
2. The method changes: metamodel, scripts, schema, skills, templates and docs. Systems42's own wiki moves with the step.
3. The known projects move. A maintainer runs the step by hand in each.

In a project with an installed Starter Kit, `update` ([[RDM-002-starter-kit-update|RDM-002]]) runs the same step, as [[FR-066-migrate-project-files-when-the-metamodel-changes|FR-066]] describes ([[SRC-057-cohesion-issue-with-two-directories-captured-and-sources#Closing round|closing-round decision]]). The step is therefore a frozen step as [[DR-053-ship-project-changing-metamodel-changes-as-frozen-migration|DR-053]] defines it. [[FR-067-lint-sends-an-outdated-project-to-update|FR-067]] follows later.

**Done when.**

- A project on metamodel 0.8 moves in one step. No file is lost, and every source record's sha256 still matches its original.
- On a working tree with uncommitted or untracked files the step stops before it changes anything, as [[FR-066-migrate-project-files-when-the-metamodel-changes|FR-066]] asks of `update`. It says to commit or stash them, or to move uncommitted inbox files to a folder outside the project until the step is done.
- A second run of the step changes nothing.
- Sync refuses a project that has not moved and names the command to run.
- The step lists what it leaves to a human: mentions of `raw/` in running text, and functional requirements with an implementation claim whose text it changed.
- A new project starts with `inbox/` and `archive/`.
