---
id: ACT-001
type: diagram
title: Capture raw input into the spec
status: draft
created: 2026-10-06
updated: 2026-12-16
sources: ["[[raw/sources/SRC-005-capture-loop-definition]]", "[[SRC-013-implement-loop-definition]]", "[[SRC-052-chained-runs-and-sources-from-outside-the-inbox]]", "[[SRC-054-recovery-report-capture-at-1315203]]"]
related: ["[[DT-003-capture]]", "[[ACT-002-inspect]]", "[[DT-020-resolve]]", "[[ACT-003-resolve]]", "[[ISS-008-clarify-loop-is-referenced-but-undefined]]", "[[FR-029-implement-requirements]]", "[[FR-033-warn-on-changes-to-delivered-requirements]]", "[[ACT-005-recover]]", "[[FR-038-answer-recovery-gaps-in-a-closing-round]]", "[[FR-043-capture-a-source]]", "[[FR-057-capture-a-source-that-is-not-yet-in-the-inbox]]"]
tags: [diagram]
diagram-type: activity
syntax: plantuml
shows: ["[[DT-003-capture]]", "[[ACT-003-resolve]]", "[[FR-033-warn-on-changes-to-delivered-requirements]]"]
---

# Capture raw input into the spec

> [!note] Planned replacement
> [[FR-043-capture-a-source|FR-043]] is the maintained definition of the Capture
> flow. If a diagram is needed, generate it from the use case's main flow and
> extensions and use it to replace this diagram
> ([[SRC-054-recovery-report-capture-at-1315203#Closing round|closing-round decision]]).

**Trigger.** A human provides raw input (text documents, graphics, slides, audio, …) and triggers the AI to fill the spec. The input may also be a source that is not a file in the inbox, such as a GitHub issue ([[FR-057-capture-a-source-that-is-not-yet-in-the-inbox|FR-057]]).

```plantuml
@startuml
|Human|
start
:Provide raw input (text, graphics, slides, audio);
|AI|
if (Input is a file in the inbox?) then (no)
  :Show the proposed raw file in the chat;
  |Human|
  :Ask for changes if needed and approve it;
  |AI|
  :Create the file in the inbox and commit it;
  if (Asked only for the file?) then (yes)
    stop
  else (no)
  endif
else (yes)
endif
if (Input already clean markdown?) then (no)
  :Transform the input into clean, uniform markdown;
else (yes)
endif
:Decide which spec chapters each part of the input fits;
if (Any part fits a chapter?) then (yes)
  :File each fitting part in every chapter it fits, cross-linked;
endif
if (Any part fits no chapter?) then (yes)
  :Create questions or Issues for a human (Resolve);
endif
if (A functional requirement with delivery implemented or partial changed?) then (yes)
  :Warn the human: its delivery becomes outdated and needs an implementation check;
endif
stop
@enduml
```

**Outcome.** The spec sections touched by the input are updated and cross-linked. Every piece of input that could not be placed exists as a question or Issue for a human.

**Related.** [[DT-003-capture]], [[ACT-002-inspect]] (the loop that checks what Capture filed), and [[FR-033-warn-on-changes-to-delivered-requirements]]. The wiki's own instance of this loop is the `sys42-capture` skill ([[BB-006-loop-skills]]). The input kinds are listed in the not-yet-captured source "Additional Requirements" (`raw/` inbox).

> [!assumption]
> The actors are a generic "Human" and "the AI"; the source does not say which stakeholder roles may trigger a capture.
