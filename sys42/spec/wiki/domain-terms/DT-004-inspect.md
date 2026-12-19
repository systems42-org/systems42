---
id: DT-004
type: domain-term
title: Inspect
status: draft
created: 2026-10-06
updated: 2026-12-10
sources:
- '[[SRC-006-inspect-loop-definition]]'
related:
- '[[ACT-002-inspect]]'
- '[[DT-003-capture]]'
- '[[ISS-009-inspect-vocabulary-collides-with-constraint-type]]'
- '[[DT-020-resolve]]'
- '[[ISS-008-clarify-loop-is-referenced-but-undefined]]'
- '[[DT-025-recover-loop]]'
- '[[DT-028-rule]]'
tags:
- domain-term
aliases:
- inspect loop
- inspection
- audit
- GLO-004
- GLO-004-inspect
bounded-context: Systems42 method
agreed: false
stereotype: null
---

# Inspect

**Definition.** The loop in which the AI checks the content of the Systems42 spec against predefined [[DT-028-rule|rules]] and adds every finding to the list of Issues for humans to [[DT-020-resolve|resolve]].

**In context.** Inspect is the quality loop of a Systems42 spec: it never adds new knowledge, it only judges what [[DT-003-capture|Capture]] has already filed. It runs either automatically — after a capture, or at fixed intervals — or when a human explicitly asks for it. Its output feeds [[DT-020-resolve|Resolve]]. This wiki runs its own instance of the loop as the `sys42-inspect` skill ([[BB-006-loop-skills]]; the structural edge check is part of it); the loop's flow is modelled in [[ACT-002-inspect]]. Until ADR-0030 the loop was called *audit*.

**Distinguish from.** [[DT-003-capture|Capture]] — brings raw input *into* the spec; Inspect only checks what is there. [[DT-020-resolve|Resolve]] — the human-driven loop that answers the Issues Inspect raises ([[ISS-008-clarify-loop-is-referenced-but-undefined]]). *Constraint* (the content type, a limit on the solution space): **not** what the source means by "rules/guardrails/constraints". Those are [[DT-028-rule|rules]], the checks the spec itself is held to ([[ISS-009-inspect-vocabulary-collides-with-constraint-type]]).

> [!note] Notes
> The source says "time-triggered (e.g. after capture or at certified intervals)". "After capture" is an *event* trigger, not a time trigger, so the definition above separates automatic (event or schedule) from explicit human triggering. "Certified intervals" is read as a dictation slip for *certain intervals*. Whether the list of Issues is a *backlog* is the author's own open question ("backlog?") and is not settled here.
