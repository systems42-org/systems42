---
id: DT-003
type: domain-term
title: Capture
status: draft
created: 2026-10-06
updated: 2026-12-19
sources:
- '[[SRC-005-capture-loop-definition]]'
- '[[SRC-048-a-loop-s-procedure-belongs-in-its-skill]]'
related:
- '[[ACT-001-capture]]'
- '[[DT-004-inspect]]'
- '[[DT-020-resolve]]'
- '[[ISS-008-clarify-loop-is-referenced-but-undefined]]'
- '[[DT-025-recover-loop]]'
- '[[FR-043-capture-a-source]]'
- '[[DT-038-inbox]]'
- '[[DT-039-archive]]'
tags:
- domain-term
aliases:
- capture loop
- ingest
- GLO-003
- GLO-003-capture
bounded-context: Systems42 method
agreed: false
stereotype: null
---

# Capture

**Definition.** The loop in which humans provide raw input and trigger the AI to fill the Systems42 spec: the input is transformed into clean, uniform markdown, filed into the spec chapters it belongs to and cross-linked, and whatever cannot be filed becomes questions or Issues for a human to answer.

**In context.** Capture is the entry point of all knowledge into a Systems42 spec. This wiki runs its own instance of the loop as the `sys42-capture` skill ([[BB-006-loop-skills]]); the loop's flow is modelled in [[ACT-001-capture]]. Until ADR-0029 the loop was called *ingest*; the archive folder `raw/ingested/` kept that name until metamodel 0.8 renamed it `raw/captured/`, and metamodel 0.9 moved it to `archive/captured/`. Capture asks the human twice: the **opening round** asks one question at a time before any page is written, and the **closing round** asks the remaining questions as one numbered batch after writing.

**Distinguish from.** [[DT-004-inspect|Inspect]] — checks the spec against its rules and raises findings; never adds knowledge, only judges what Capture filed. [[DT-020-resolve|Resolve]] — the human-driven loop that answers the questions Capture leaves behind ([[ISS-008-clarify-loop-is-referenced-but-undefined]]).

> [!note] Notes
> "Spec chapters" in the source are read as the req42 sections ([[req42]]) and arc42 sections; confirmation from the team is pending.
