---
id: SRC-048
type: source
title: A loop's procedure belongs in its skill
status: captured
created: 2026-12-08
updated: 2026-12-08
tags: [source]
source-type: document
origin: archive/captured/workflows-into-skills.md
captured: 2026-12-08
sha256: 841836f88dbed393b9b44073197f0537993f5986c4956aa7e53e25dd0401e4d5
captured-pages: ["[[FR-049-keep-each-loop-s-procedure-in-one-skill]]", "[[BB-005-workflows]]", "[[BB-006-loop-skills]]", "[[DT-003-capture]]", "[[FR-040-evolve-the-method]]", "[[STK-002-requirements-engineers]]"]
---

# A loop's procedure belongs in its skill

A maintainer's proposal from 7 December 2026, in MADR shape with a concept: every loop's procedure moves from `_system/workflows/` into its own `sys42-` skill, and `requirements-wiki` and `grill-requirements` go away (meta#191).

## Closing round
1. [[STK-002-requirements-engineers]] lists "answers during grilling sessions" under `provides:`. Change it? → Yes: "answers in Capture's opening and closing rounds".
2. `AGENTS.md` says to raise an Issue on a contradiction and also to ask before filing. A wiki Issue? → No. The migration makes both rules say "ask first" (meta#191).
3. Do the opening and closing round get their own domain-term pages? → No. [[DT-003-capture]] defines both.
4. After the migration, should the requirement pages that name `_system/workflows/` paths link [[BB-006-loop-skills]] instead of a new path? → Yes. Paths then live only in the architecture.

## Decisions while grilling
- The folder layout is architecture, not a requirement. The current layout becomes [[BB-005-workflows]] (`state: current`, superseded by [[BB-006-loop-skills]]), the target layout [[BB-006-loop-skills]] (`state: planned`). The story names no paths and no prefix.
- One story under [[FR-040-evolve-the-method]], from the maintainer's view, priority Should: [[FR-049-keep-each-loop-s-procedure-in-one-skill]]. A command for every loop is one of its criteria, not a separate story for the requirements engineer.
- Skill names must not collide with a host repository's skills. Installing Systems42 into an existing repository is not described in the wiki yet, so the criterion carries an assumption.
- The questioning pass before writing is called the **opening round**. It pairs with the closing round. "Clarifying questions" would recall the old Clarify loop, and "elicitation" covers all of Capture.
- The paths in existing pages ([[DT-003-capture]], [[DT-004-inspect]], [[ACT-001-capture]], [[ACT-002-inspect]], [[FR-016-spec-inspection]], [[QR-010-small-agent-context]]) stay until the migration lands.
- No decision record: the choice is cheap to reverse, as the source argues.
