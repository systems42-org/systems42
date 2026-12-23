---
id: DT-023
type: domain-term
title: Implementation baseline
status: draft
created: 2026-10-27
updated: 2026-12-23
sources:
- '[[SRC-013-implement-loop-definition]]'
- '[[SRC-060-delivery-py-marks-a-requirement-outdated-when-only-a-link-s]]'
related:
- '[[DT-021-implement-loop]]'
- '[[DT-022-delivery-status]]'
- '[[FR-031-track-requirement-delivery]]'
- '[[FR-032-detect-requirement-drift]]'
tags:
- domain-term
aliases:
- baseline
- GLO-023
- GLO-023-implementation-baseline
bounded-context: Systems42 requirements workflow
agreed: false
stereotype: null
---

# Implementation baseline

**Definition.** The latest Git commit that changed a requirement's delivery fields and recorded an active checked state (`implemented` or `partial`), representing the page version used for that check.

**In context.** The drift check compares the current requirement page with the implementation baseline, ignoring the delivery fields themselves and a moved folder in a link ([[FR-032-detect-requirement-drift|FR-032]]). Git history provides the commit reference; the requirement page stores the verification timestamp. A transition to `outdated` does not replace the baseline, so repeated checks keep detecting the same drift. A human-confirmed recheck records the active state and a new timestamp, creating a new baseline.

**Distinguish from.** A goal baseline is the measured starting value of a goal metric, not a Git revision ([[ISS-002-goal-baselines-missing]]).
