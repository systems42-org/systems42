---
id: BB-006
type: building-block
title: Loop skills
status: draft
created: 2026-12-08
updated: 2026-12-12
sources: ["[[SRC-048-a-loop-s-procedure-belongs-in-its-skill]]"]
related: ["[[DT-003-capture]]", "[[DT-004-inspect]]", "[[DT-020-resolve]]"]
tags: [building-block]
parent: "[[CTX-001-systems42-scope]]"
drivers: ["[[FR-049-keep-each-loop-s-procedure-in-one-skill]]", "[[QR-002-harness-independence]]", "[[QR-010-small-agent-context]]"]
decisions: ["[[DR-037-agents-md-and-agents-skills-as-canonical-locations]]"]
uses: ["[[BB-002-metamodel]]"]
location: .agents/skills/
state: current
superseded-by:
---

# Loop skills

> follows [[arc42]] (section 5, black box)

## Purpose / Responsibility

Holds the procedure of each loop in one Agent Skill, `.agents/skills/sys42-<loop>/`: `sys42-bootstrap`, `sys42-capture`, `sys42-implement`, `sys42-inspect`, `sys42-recover`, `sys42-report` and `sys42-resolve`, plus `sys42-new-project`. A short procedure stands in the `SKILL.md`. A long one goes into reference files in the same folder, linked one level deep: the opening round and the sources from outside the inbox in `sys42-capture`, the relations checks in `sys42-inspect`. A rule that applies to every edit stands once in `AGENTS.md`.

## Interfaces

- Started by command (`/sys42-capture`) or in plain language through the skill's description. Docs use the loop names; the `sys42-` prefix is technical only, so the skills do not collide with a host repository's own.
- Claude Code reaches the skills through links in `.claude/skills/` ([[DR-037-agents-md-and-agents-skills-as-canonical-locations|DR-037]]).
- Reads the templates and types of the [[BB-002-metamodel|metamodel]].
- Shipped to derived projects by [[BB-004-product-export-and-sync|product export and sync]]. The sync does not remove retired skills, so derived projects are cleaned up once by hand.
