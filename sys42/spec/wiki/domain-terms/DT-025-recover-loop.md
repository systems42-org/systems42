---
id: DT-025
type: domain-term
title: Recover loop
status: draft
created: 2026-11-21
updated: 2026-12-19
sources:
- '[[SRC-037-recover-loop-definition]]'
related:
- '[[DT-003-capture]]'
- '[[DT-004-inspect]]'
- '[[DT-020-resolve]]'
- '[[DT-021-implement-loop]]'
- '[[DT-026-abstraction]]'
- '[[ACT-005-recover]]'
- '[[FR-035-recover-requirements-and-architecture-from-existing-code]]'
tags:
- domain-term
aliases:
- Archeology
- archaeology
- reverse engineering
- inventory
bounded-context: Systems42 requirements workflow
agreed: false
stereotype: null
---

# Recover loop

**Definition.** The Recover loop reads existing code at a fixed revision, from the top of the requirements hierarchy down to a chosen depth, and turns it into a report of abstractions, evidence and gaps that the human answers and then hands to Capture.

**In context.** Recover is the fifth loop. It runs where code exists before its specification, for example when Systems42 is adopted for an existing product. It writes no wiki pages: its report lands in the inbox as a source, and [[DT-003-capture|Capture]] turns the selected parts into pages. It is the reverse direction of the [[DT-021-implement-loop|Implement loop]], which goes from requirement to code.

**Distinguish from.** [[DT-003-capture|Capture]] turns any source into pages; Recover produces a source. [[DT-004-inspect|Inspect]] checks the specification against its own rules; Recover compares the specification with code. Delivery evidence for a requirement that already exists stays with Implement: Recover only reports that the evidence is missing. Recover never derives goals, stakeholders or decision rationale from code; it asks for them.
