---
id: GOAL-003
type: goal
title: Current specification at near-zero maintenance cost
status: accepted
created: 2026-10-07
updated: 2026-12-20
sources: ["[[SRC-002-visions-and-goals]]"]
related: ["[[DT-001-living-spec]]", "[[GOAL-002-reliable-specifications-faster]]", "[[GOAL-004-spec-and-code-in-sync]]", "[[ISS-002-goal-baselines-missing]]"]
tags: [goal]
stereotype: objective
parent: ["[[GOAL-001-systems42-vision]]"]
beneficiary: ["[[STK-001-business-analysts]]", "[[STK-002-requirements-engineers]]", "[[STK-004-software-system-architects]]", "[[STK-003-product-owners]]"]
metric: Human effort per captured source
baseline: "about 60 min per source; 1.5 follow-up commits per capture"
target: "≤ 15 min per source"
horizon: "2027-06"
short-title: Current spec, low upkeep
---

# Current specification at near-zero maintenance cost

## Objective

> follows [[PAM]]

- **Purpose.** The specification absorbs each new source and stays current and
  consistent — a [[DT-001-living-spec|living spec]] — without a growing
  maintenance burden.
- **Advantage.** Analyst-side teams stop losing their specifications to
  staleness, even when no code is involved.
- **Metric.** Human effort per captured source (time from a new source to
  integrated, consistent pages).

> [!assumption]
> The 60 minutes are an estimate. The follow-up commits are measured: median 1.5 commits within 7 days that change a page a capture created (meta, 8 captures, Git history on 2026-12-02), a proxy for rework, not for effort ([[ISS-002-goal-baselines-missing|ISS-002]]).

**Parent.** [[GOAL-001-systems42-vision|GOAL-001]].

## Impact

- **Addressed stakeholders:** see `beneficiary:`.
- **Served by:** projected from the **FR backlinks** ([[DR-018-projections-from-typed-edges|DR-018]]) — none yet.

> [!note] Open points
> None.

> [!note] Notes
> - The code-independent half of the source's "Purpose 2"; the code-sync half is
>   [[GOAL-004-spec-and-code-in-sync|GOAL-004]].
