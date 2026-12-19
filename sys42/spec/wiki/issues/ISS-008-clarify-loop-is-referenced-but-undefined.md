---
id: ISS-008
type: issue
title: The Clarify loop is referenced by Capture and Inspect but nowhere defined
status: resolved
created: 2026-10-06
updated: 2026-12-01
sources: ["[[SRC-005-capture-loop-definition]]", "[[SRC-006-inspect-loop-definition]]", "[[SRC-010-clarify-loop-definition]]"]
related: ["[[DT-003-capture]]", "[[ACT-001-capture]]", "[[DT-004-inspect]]", "[[ACT-002-inspect]]", "[[DT-020-resolve]]", "[[ACT-003-resolve]]", "[[FR-028-resolve-open-issues-with-the-ai]]"]
tags: [issue]
severity: major
kind: gap
raised-by: agent
resolved: 2026-10-16
---

# The Clarify loop is referenced by Capture and Inspect but nowhere defined

**What's unresolved.** Both loop definitions dictated on 2026-10-06 end with "(cf. clarify)": Capture hands unplaceable input to it as questions or Issues, and Inspect hands findings to it. No *captured* source defines what Clarify is, who runs it, what it consumes and what it produces. **Update 2026-10-06:** a source "Clarify - the third loop.md" has since arrived in the `raw/` inbox; capturing it should resolve this Issue.

**Affects.** [[DT-003-capture]] and [[DT-004-inspect]] (their "Distinguish from" entries), [[ACT-001-capture]] (step 4's hand-off), [[ACT-002-inspect]] (step 2's hand-off), and the wiki's own procedure in `_system/workflows/capture.md`, whose step 6 ("ask first, then flag") is probably the wiki's instance of Clarify but cannot say so yet.

**Context / evidence.** [[SRC-005-capture-loop-definition]]: "2b: If not, AI creates questions or issued to be answered by a human (cf. clarify)". [[SRC-006-inspect-loop-definition]]: "Any findings are added to the list of issues (backlog?) to be clarified by humans (cf. clarify)".

**Options.**
1. Clarify is a third loop: humans answer the open questions/Issues and the answers flow back into the spec — the wiki's grilling round would be its instance. Implies a third source and a third workflow rename (`grilling` → clarify?).
2. Clarify is not a loop but the Issue backlog itself; "cf. clarify" just points at where questions land. Implies no new workflow, only a glossary term.
3. Clarify is both: the backlog *and* the human-driven loop that drains it.

**Resolution.** Option 3, decided 2026-10-16 while capturing [[SRC-010-clarify-loop-definition]]: Clarify is the human-driven third loop ([[DT-020-resolve]], [[ACT-003-resolve]], product feature [[FR-028-resolve-open-issues-with-the-ai]]); the Issue list is its input. Parked: a wiki-side `_system/workflows/clarify.md` (the grilling round of Capture step 6 is the nearest instance) needs a PR.
