---
id: ACT-002
type: diagram
title: Inspect the spec against its rules
status: draft
created: 2026-10-06
updated: 2026-12-08
sources: ["[[SRC-006-inspect-loop-definition]]", "[[SRC-013-implement-loop-definition]]"]
related: ["[[DT-004-inspect]]", "[[ACT-001-capture]]", "[[ISS-009-inspect-vocabulary-collides-with-constraint-type]]", "[[DT-020-resolve]]", "[[ACT-003-resolve]]", "[[ISS-008-clarify-loop-is-referenced-but-undefined]]", "[[FR-029-implement-requirements]]", "[[FR-032-detect-requirement-drift]]", "[[ACT-005-recover]]", "[[FR-016-spec-inspection]]"]
tags: [diagram]
aliases: [Inspect the spec against its guardrails]
diagram-type: activity
syntax: plantuml
shows: ["[[DT-004-inspect]]", "[[ACT-001-capture]]", "[[ACT-003-resolve]]", "[[FR-032-detect-requirement-drift]]"]
---

# Inspect the spec against its rules

**Trigger.** A [[ACT-001-capture|Capture]] has just finished, a fixed interval has elapsed, or a human asks for an inspection.

```plantuml
@startuml
|AI|
start
:Check the spec content against the rules;
if (Any finding?) then (yes)
  if (Duplicates an open Issue?) then (yes)
    :Extend that Issue;
  else (no)
    :Add the finding to the list of Issues for a human (Resolve);
  endif
else (no)
endif
:Run the delivery drift check on requirements marked implemented or partial;
if (Content changed after the implementation baseline?) then (yes)
  :Mark delivery outdated and report the diff;
endif
stop
@enduml
```

**Outcome.** Requirement content is unchanged. The list of Issues holds one entry per consistency finding, and changed delivered requirements are marked `outdated` with their diffs available for review.

**Related.** [[DT-004-inspect]], [[FR-029-implement-requirements]] and [[FR-032-detect-requirement-drift]]. The wiki's own instance of this loop is the `sys42-inspect` skill ([[BB-006-loop-skills]]), with its relations check as the edge-graph sub-check.

> [!assumption]
> The actors are a generic "Human" and "the AI"; the source does not say which stakeholder roles may trigger an inspection. The wiki's own instance also auto-fixes high-confidence mechanical findings (exact-match broken links) instead of filing them, which the source does not provide for — put to the human as an open question.
