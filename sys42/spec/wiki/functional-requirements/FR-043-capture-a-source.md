---
id: FR-043
type: functional-requirement
title: Capture a source
status: draft
created: 2026-12-04
updated: 2026-12-17
sources: ["[[SRC-005-capture-loop-definition]]", "[[SRC-013-implement-loop-definition]]", "[[SRC-052-chained-runs-and-sources-from-outside-the-inbox]]", "[[SRC-054-recovery-report-capture-at-1315203]]"]
related: ["[[DT-003-capture]]", "[[ACT-001-capture]]"]
tags: [functional-requirement]
stereotype: use-case
level: sea
primary-actor: "[[STK-002-requirements-engineers]]"
scope-building-block: "[[CTX-001-systems42-scope]]"
parent: []
building-blocks: ["[[BB-006-loop-skills]]"]
priority: Must
lane: backbone
order:
goal: ["[[GOAL-002-reliable-specifications-faster]]", "[[GOAL-003-current-spec-at-near-zero-maintenance]]"]
delivery: implemented
delivery-checked: 2026-12-17T16:33:57+01:00
---

# Capture a source

## Goal

**Primary actor.** [[STK-002-requirements-engineers|Requirements engineers]].
**Scope.** [[CTX-001-systems42-scope|Systems42]].
**Goal.** Incorporate one source into a typed, cross-linked specification.

**Source contributor.** The person carrying out this use case, for example
a requirements engineer or a business analyst. The source contributor
supplies the source, answers questions and makes the decisions in the flow.

## Rationale

New knowledge reaches the specification with traceable evidence and less
manual rewriting and sorting.

## Stakeholders & interests

- [[STK-001-business-analysts|Business analysts]] need decisions, requirements
  and open points from sources such as
  meeting transcripts to reach the specification without manual rewriting
  ([[FR-014-capture-a-meeting-transcript|FR-014]]).
- [[STK-003-product-owners|Product owners]],
  [[STK-004-software-system-architects|software/system architects]],
  [[STK-005-development-teams|development teams]],
  [[STK-006-it-management|IT management]],
  [[STK-007-subject-matter-experts|subject matter experts]],
  [[STK-009-workshop-facilitator|workshop facilitators]] and
  [[STK-011-power-users|power users]] can contribute knowledge and need its
  interpretation and source to remain traceable.

## Preconditions

- An existing Systems42 specification provides its project rules.

## Trigger

A source contributor asks Systems42 to capture a source.

## Main flow

1. The contributor identifies one source.
2. Systems42 resolves the source.
3. Systems42 asks a question about the source's meaning, terminology or
   conflicts in the opening round.
4. The contributor answers. Repeat steps 3–4 as needed until Systems42 and
   the contributor share enough understanding to draft the capture.
5. Systems42 records the source's provenance and a digest of the original.
6. Systems42 reads the source and presents its key takeaways and proposed
   emphasis.
7. The contributor confirms or clarifies what the capture should emphasize.
8. Systems42 integrates the relevant knowledge into typed pages. It extends
   existing pages that cover the concept and cross-links the affected pages.
9. Systems42 presents remaining contradictions, gaps and ambiguities in a
   numbered closing round.
10. The contributor answers the questions they can and identifies any they
    want to defer.
11. Systems42 documents both rounds in the source record, applies confirmed
    decisions and files linked Issues for unresolved gaps.
12. Systems42 checks and corrects the created and updated pages until they
    meet the project's required structure and linking rules
    ([[SRC-054-recovery-report-capture-at-1315203#Appendix on checking captured pages|decision note]]).
13. Systems42 updates the index, archives the original and commits the capture.

## Extensions

- *2a.* The source is outside the inbox. Systems42 and the contributor
  follow [[FR-057-capture-a-source-that-is-not-yet-in-the-inbox|File a source for capture]]
  to approve and file it. Resume at step 3 with the approved file.
- *2b.* The source is absent or ambiguous.

  1. Systems42 offers the available candidates.
  2. The contributor identifies the intended source. Resume at step 2 of
     the main flow.

- *2c.* The original has already been archived. Systems42 points to the
  existing source record and ends this run.
- *4a.* The contributor defers a question. Systems42 carries it into the
  closing round if drafting can proceed with the shared understanding
  already reached and proceeds to step 5. If the answer is needed for
  drafting, Systems42 waits at the open question and resumes at step 4
  when the contributor answers.
- *6a.* The source needs normalization. Systems42 derives readable working
  text and keeps the original intact. Supported formats are specified in
  [[FR-002-multi-format-source-capture|FR-002]]. Resume at step 6.
- *6b.* A revision-bound source includes a finding that has gone stale.
  Systems42 flags the change in the evidence. The contributor decides how
  to use the finding at step 7.
- *8a.* A requirement's stereotype or place in the hierarchy needs a
  decision.

  1. Systems42 asks the contributor for the choice.
  2. The contributor makes the choice. Resume at step 8 of the main flow.

- *8b.* The draft changes a requirement already recorded as implemented or
  partial. Systems42 warns that its delivery needs rechecking under
  [[FR-033-warn-on-changes-to-delivered-requirements|FR-033]]. Resume at step 8.

- *8c.* The run is interrupted during steps 8–13, before the capture commit.

  1. Systems42 preserves the draft changes.
  2. The contributor asks to resume the run.
  3. Systems42 reviews the draft and available decision record, carries
     forward confirmed decisions and asks for decisions that are missing.
  4. The contributor answers any outstanding questions. Resume at the
     first incomplete step of the main flow
     ([[SRC-054-recovery-report-capture-at-1315203#Closing round|closing-round decision]]).
- *9a.* No questions remain after drafting. Systems42 reports that the closing
  round has no questions and continues at step 11.
- *11a.* A decision may settle an existing Issue.

  1. Systems42 asks explicitly whether to resolve the Issue.
  2. The contributor decides whether to resolve it.
  3. Systems42 resolves the Issue with the contributor's explicit approval.
     Otherwise the Issue stays open and can be linked to the new evidence.
     Continue step 11 with any remaining decisions.

## Minimal guarantee

Before the opening round is complete, the run writes no wiki page and
files no Issue.

The original source content stays intact. If Capture is interrupted after
drafting starts, the draft changes remain available for resumption. Systems42
creates the capture commit only when the capture completes.

## Success guarantee

The created and updated pages follow the project's required structure and
linking rules. Unresolved questions about the content are recorded as
linked Issues.

The index lists the changed pages. The pages and source record link to each
other. The source record contains the opening-round decisions and closing-round
questions and answers, and points to the archived original matching its recorded
digest. One commit contains the wiki changes, provenance and archive move.

## Special requirements

- [[CON-001-human-decides-agent-proposes|CON-001]] governs decisions about
  requirement meaning and Issue resolution.
- Captured pages use the project's specified language.
- Human effort per captured source follows the target in
  [[GOAL-003-current-spec-at-near-zero-maintenance|GOAL-003]]
  ([[SRC-054-recovery-report-capture-at-1315203#Closing round|closing-round decision]]).
- [[DT-004-inspect|Inspect]] checks what was captured.
  [[DT-020-resolve|Resolve]] handles the remaining Issues.

## Hierarchy

- **Parent:** none.
- **Children:** [[FR-014-capture-a-meeting-transcript|FR-014]].

> [!note] Open points
> None.
