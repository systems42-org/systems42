---
id: ISS-025
type: issue
title: Should Recover's report also wait for approval before it enters the inbox?
status: open
created: 2026-12-12
updated: 2026-12-12
sources: ["[[SRC-052-chained-runs-and-sources-from-outside-the-inbox]]"]
related: ["[[FR-057-capture-a-source-that-is-not-yet-in-the-inbox]]", "[[FR-036-recover-a-scope-into-a-recovery-report]]", "[[FR-035-recover-requirements-and-architecture-from-existing-code]]", "[[ACT-005-recover]]", "[[CON-001-human-decides-agent-proposes]]"]
tags: [issue]
severity: minor
kind: question
category:
raised-by:
owner:
resolved: null
---

# Should Recover's report also wait for approval before it enters the inbox?

**What's unresolved.** A source from outside the inbox becomes a file only after the human has approved its text. [[ACT-005-recover|Recover]] writes its report into the inbox itself, before its closing round. Whether the report has to wait for approval too is open. Until then it is an exception.

**Affects.** [[FR-057-capture-a-source-that-is-not-yet-in-the-inbox|FR-057]], [[FR-035-recover-requirements-and-architecture-from-existing-code|FR-035]], [[FR-036-recover-a-scope-into-a-recovery-report|FR-036]], [[ACT-005-recover|ACT-005]].

**Context / evidence.** The `sys42-recover` skill writes the report to the inbox; a later Capture run takes it as an ordinary source. The rule for sources from outside comes from [[SRC-052-chained-runs-and-sources-from-outside-the-inbox|SRC-052]].

**Options.**
1. The exception stays: the report is the agent's own analysis and meant to be checked as a file. An unfinished run can leave an unchecked report in the inbox.
2. Recover shows its report in the chat and writes it only after approval: one rule for everything the agent puts into the inbox. Long reports have to be read in the chat.

**Resolution.**
