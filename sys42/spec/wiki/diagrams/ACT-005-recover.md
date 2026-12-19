---
id: ACT-005
type: diagram
title: Recover a specification from existing code
status: draft
created: 2026-11-21
updated: 2026-12-19
sources: ["[[SRC-037-recover-loop-definition]]"]
related: ["[[DT-025-recover-loop]]", "[[DT-026-abstraction]]", "[[ACT-001-capture]]", "[[ACT-002-inspect]]", "[[ACT-004-implement]]", "[[FR-035-recover-requirements-and-architecture-from-existing-code]]", "[[CON-001-human-decides-agent-proposes]]", "[[FR-038-answer-recovery-gaps-in-a-closing-round]]", "[[FR-036-recover-a-scope-into-a-recovery-report]]"]
tags: [diagram]
diagram-type: activity
syntax: plantuml
shows: ["[[STK-002-requirements-engineers]]", "[[STK-004-software-system-architects]]", "[[DT-025-recover-loop]]", "[[DT-026-abstraction]]", "[[FR-036-recover-a-scope-into-a-recovery-report]]", "[[FR-038-answer-recovery-gaps-in-a-closing-round]]", "[[ACT-001-capture]]", "[[ACT-004-implement]]"]
---

# Recover a specification from existing code

**Trigger.** A human wants existing code reflected in the specification.

```plantuml
@startuml
|Human|
start
:Name the scope (a repository or a path in one), optionally one feature or building block to recover one level deeper;
|Agent|
:Read what the wiki holds for the scope and pin the code revision;
:Work top-down to the depth limit, write each finding as an abstraction with its evidence;
note right
  A finding that restates code is lifted to the
  capability it serves, or cut. A goal, stakeholder
  or rationale the code suggests becomes a question,
  never a finding.
end note
:Compare the findings with the wiki: covered, missing or in conflict;
note right
  A conflict with a requirement goes to the human,
  the agent never picks a side. Missing delivery
  evidence is reported, the check belongs to Implement.
end note
:Write the report to the inbox, ask the gaps one at a time, top-down;
|Human|
:Answer, defer or reject each gap;
|Agent|
:Record the answers in the report;
note right
  Unanswered gaps stay open in the report.
  Capture's closing round asks them again or files Issues.
end note
|Human|
:Select what goes on to Capture;
stop
@enduml
```

**Outcome.** A fixed-revision report in the inbox, with abstractions, evidence, answered gaps and open gaps, ready for a grill-gated Capture.

**Related.** [[DT-025-recover-loop]], [[FR-035-recover-requirements-and-architecture-from-existing-code]].
