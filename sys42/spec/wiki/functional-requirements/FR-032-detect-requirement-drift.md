---
id: FR-032
type: functional-requirement
title: Detect requirement drift
status: draft
created: 2026-10-27
updated: 2026-12-23
sources: ["[[SRC-013-implement-loop-definition]]", "[[SRC-060-delivery-py-marks-a-requirement-outdated-when-only-a-link-s]]"]
related: ["[[FR-029-implement-requirements]]", "[[FR-031-track-requirement-delivery]]", "[[DT-023-implementation-baseline]]", "[[ACT-002-inspect]]", "[[FR-016-spec-inspection]]"]
tags: [functional-requirement]
stereotype: agile
level: story
parent: ["[[FR-029-implement-requirements]]"]
priority: Should
lane: backbone
order:
goal: ["[[GOAL-004-spec-and-code-in-sync]]"]
delivery: implemented
delivery-checked: 2026-12-23T19:10:32+01:00
---

# Detect requirement drift

## Story

> follows [[user-story-format]], [[INVEST]]

As a [[STK-002-requirements-engineers|requirements engineer]] I want **Inspect to compare delivered requirements with their implementation baseline**, so that **a changed specification cannot silently retain an out-of-date implementation claim**.

**Acceptance criteria.** > follows [[acceptance-criteria]]
- Given a requirement with delivery `implemented` or `partial`, when the delivery check runs, then it compares the current page with its implementation baseline while ignoring the `delivery` and `delivery-checked` fields.
- Given any other part of the requirement page has changed since the baseline, when the check runs, then it sets delivery to `outdated` and reports the page diff. A moved folder in a link, as in the next criterion, is no such change.
- Given a relative Markdown link or a wikilink differs from the baseline only in the folder of its target, and the target lies inside `sys42/spec/` before and after, when the check runs, then it reports no drift for that link, also when the requirement page itself has moved ([[SRC-060-delivery-py-marks-a-requirement-outdated-when-only-a-link-s#Decisions in the opening round|decision]]).
- Given a link now names another file or another anchor, or its text has changed, when the check runs, then it reports drift.
- Given the target of an external link, or of a link that leaves `sys42/spec/`, has changed in any part, when the check runs, then it reports drift.
- Given the requirement changed only by a typo or another edit that may not change its meaning, when the check finds drift, then the previous delivery value is not restored until the human has reviewed the diff and explicitly confirmed that no functional change occurred.
- Given a requirement is already `outdated` and the check still finds drift against its baseline, when Inspect runs again without new changes, then the same drift is reported without creating duplicate findings.
- Given a requirement is `outdated` and the check finds no drift against its baseline, when the check runs, then it reports that a human can confirm the earlier delivery value, leaves `delivery` unchanged, and does not end as a clean run until a human has decided ([[SRC-060-delivery-py-marks-a-requirement-outdated-when-only-a-link-s#Closing round|decision]]).
- Given a human requests an implementation PR to merge, when the branch has been updated from `main`, then the delivery check runs again and changed requirement criteria are rechecked before merge.

**Hierarchy**

- **Parent:** [[FR-029-implement-requirements|FR-029]].
