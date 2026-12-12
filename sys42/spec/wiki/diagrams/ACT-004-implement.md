---
id: ACT-004
type: diagram
title: Implement a functional requirement
status: draft
created: 2026-10-27
updated: 2026-12-12
sources: ["[[SRC-013-implement-loop-definition]]", "[[SRC-039-verify-delivery-of-already-built-stories]]", "[[SRC-053-start-implement-from-a-roadmap-entry-or-building-block]]"]
related: ["[[DT-021-implement-loop]]", "[[DT-022-delivery-status]]", "[[DT-023-implementation-baseline]]", "[[DT-024-use-case-slice]]", "[[ACT-001-capture]]", "[[ACT-002-inspect]]", "[[ACT-003-resolve]]", "[[FR-029-implement-requirements]]", "[[CON-001-human-decides-agent-proposes]]", "[[ACT-005-recover]]", "[[FR-039-verify-the-delivery-of-a-story-that-is-already-built]]", "[[FR-059-start-implement-from-a-roadmap-entry-or-building-block]]"]
tags: [diagram]
diagram-type: activity
syntax: plantuml
shows: ["[[STK-002-requirements-engineers]]", "[[STK-005-development-teams]]", "[[DT-021-implement-loop]]", "[[DT-022-delivery-status]]", "[[DT-023-implementation-baseline]]", "[[DT-024-use-case-slice]]", "[[ACT-003-resolve]]", "[[FR-029-implement-requirements]]", "[[FR-039-verify-the-delivery-of-a-story-that-is-already-built]]", "[[FR-059-start-implement-from-a-roadmap-entry-or-building-block]]"]
---

# Implement a functional requirement

**Trigger.** A human wants one or more functional requirements, a use-case slice, a roadmap entry or a building block implemented.

```plantuml
@startuml
|Human|
start
:Select the requirement or use-case slice (one story or one slice by default), or a roadmap entry or building block;
|Agent|
if (Roadmap entry or building block selected?) then (yes)
  :Propose the open requirements it links to, with the link for each, ask if there are too few;
  |Human|
  :Confirm or shorten the proposal;
  |Agent|
endif
:Check that the selected criteria exist, list open Issues, quality requirements and constraints, mark each blocking or non-blocking for this slice;
if (Blocking question?) then (yes)
  :Route it to Resolve, do not implement around it;
  note right
    From a roadmap entry or building block,
    the human can remove the blocked requirement
    from the scope and the rest goes on.
  end note
  stop
endif
if (Selected stories already built?) then (yes, verify run)
  :Check every criterion with evidence, the human confirms the result table, commit the delivery to main;
  stop
endif
|Human|
:Confirm the readiness assessment, approve or edit the plan;
|Agent|
:Implement on a dedicated branch, record Implements: FR-ID on commits;
note right
  Renewed approval if the outcome, behaviour,
  dependencies or selected criteria change.
end note
:Check every selected criterion, record pass, fail or not verified with evidence;
if (Only part of a use case completed?) then (yes)
  :Record partial and name the slice in commit trailers;
else (no)
endif
:Update delivery status and timestamp, prepare one PR with the plan and the evidence;
:Update the branch from main, rerun the drift check, recheck affected criteria if a requirement changed;
|Human|
:Review and merge the PR;
note right
  A crash before the merge leaves no delivery state on main.
  The branch can be resumed or deleted.
end note
stop
@enduml
```

**Outcome.** A human-reviewed PR records the approved plan, checked evidence and delivery state for the selected requirements.

**Related.** [[DT-021-implement-loop]], [[DT-022-delivery-status]], [[FR-029-implement-requirements]].
