---
id: SRC-054
type: source
title: Recovery report — Capture at 1315203
status: captured
created: 2026-12-16
updated: 2026-12-17
tags: [source]
source-type: document
origin: archive/captured/recovery-systems42-1315203.md
captured: 2026-12-16
sha256: 45c815ade03dad3c87e190d08d430b11e34fef5bbad4326532e126c2ab07d520
captured-pages: ["[[FR-043-capture-a-source]]", "[[ACT-001-capture]]"]
---

# Recovery report — Capture at 1315203

Recover report for the Capture flow, decision gates and source provenance at revision 1315203.

## Closing round

1. Use the existing target for human effort per captured source? **Yes.**
   FR-043 refers to [[GOAL-003-current-spec-at-near-zero-maintenance|GOAL-003]].
2. How does an interrupted Capture resume? Preserve the draft, review the
   changes, carry forward confirmed decisions and ask for missing decisions.
3. Keep the Capture flow in FR-043. Mark ACT-001 for replacement. If an activity
   diagram is needed, generate it from the use case rather than maintaining a
   second flow definition.

## Decisions in the opening round
- Recast FR-043 as a sea-level Cockburn use case and keep its existing ID.
- Record Requirements Engineers as the primary actor. Business Analysts can perform the same flow and make the same decisions.

## Appendix on checking captured pages

The [decision note](../captured/recovery-systems42-1315203-appendix.md) records
the later decision to check and correct the captured pages before completion.
Its SHA-256 digest is
`60c5d9636d11567c90326ea0527ecedd62bb862032392ae26ba5236526fa4a27`.

## Verification of interrupted Capture

On 2026-12-17, a Codex trial confirmed [[FR-043-capture-a-source|FR-043]]
extension 8c on revision `8dd095d` using a local clone and a synthetic source.
The first session stopped after drafting the requirement and source record.
A new session without the previous conversation resumed at the closing round,
kept the recorded decisions and asked only the outstanding question. The original
and both drafts had identical SHA-256 digests before and after resumption.
The trial covered decisions saved in the source record before interruption.

## Verification of Capture completion

On 2026-12-17, a Codex trial on revision `8dd095d` exercised step 12 and
extension 9a of [[FR-043-capture-a-source|FR-043]] in a local clone, using a
synthetic capture-year filter source. The Capture commit in the clone was
`b901788`.

- **Step 12 passed for a structure violation.** The clean draft passed the
  metamodel check. Adding the undeclared `capture_trial_unused` field produced
  exactly one finding. The agent removed the field without being told which
  error was inserted, reran the check successfully and then committed. The
  committed requirement was identical to the clean draft.
- **Extension 9a passed.** The agent reported that the closing round had no
  outstanding questions and continued through the Capture commit without
  asking for another decision. The source record retained the opening-round
  decisions and the archived original matched its recorded SHA-256 digest.

## Confirmation from regular use

On 2026-12-17, Peter Gerstbach confirmed from regular use that the handoff in
[[FR-043-capture-a-source|FR-043]] extension 2a works and that
[[FR-014-capture-a-meeting-transcript|FR-014]] is implemented. He also confirmed
that human effort meets the existing target of at most 15 minutes per source
in [[GOAL-003-current-spec-at-near-zero-maintenance|GOAL-003]]. These confirmations
are user-reported evidence alongside the Codex trials above.
