---
title: Recovery report — systems42 1315203
author: Codex (GPT-6), for Peter Gerstbach
date: 2026-12-16
repository: https://github.com/systems42-org/systems42
revision: 13152034b406a129ac0c18f6ea991c1f70217c29
scope: .agents/skills/sys42-capture/
depth: level 1
---

# Recovery report — systems42 1315203

## Scope and evidence

Read the Capture skill and its two reference files, the specification index,
the relevant requirements, activity diagram, decisions, constraints and
source records. The current [skill](https://github.com/systems42-org/systems42/tree/13152034b406a129ac0c18f6ea991c1f70217c29/.agents/skills/sys42-capture)
owns the procedure under FR-049. The historical workflow and separate
questioning skill cited in [#165](https://github.com/systems42-org/systems42/issues/165)
were outside this revision's scope. This is a recovery from executable agent
instructions in prose. No end-to-end Capture run was performed.

The initial revision, b8ca3d88d0edc169b74a8d76088f21930666cdb9, was three
commits behind the remote default branch and had two branch-only commits.
The change in [PR #212](https://github.com/systems42-org/systems42/pull/212)
and its merge touched the scope. The human asked to pull. The local main
branch was fast-forwarded from 5d3cf9f to 1315203 and was clean when pinned.

Observed checks: the repository skill contract passed all nine checks,
including the links to the Capture gates. A read-only check verified their
documented order, the explicit decision for issue resolution and the English
project setting. The archived originals for SRC-005 and SRC-052 both matched
the SHA-256 values in their source records. These checks cover instructions
and stored examples. Agent behavior across the flow remains unverified.

## Goals and stakeholders

See gap 1 for the primary actor. See gap 2 for the success measure. The
instructions establish the actions a human takes and the artifacts produced.

## Context and external interfaces

- **Read · covered.** A human supplies a source and makes decisions about its
  interpretation. Capture can read already filed input or obtain external
  material, for example a GitHub item or a web page. The agent brings the
  proposed source back for review. Evidence: source dispatch and
  outside-the-inbox.md. Compare FR-043 and FR-057.
- **Read · covered in architecture.** A successful capture returns linked
  wiki changes, a source trace and a versioned result to the team. Evidence:
  SKILL.md steps 5 and 7–9. Compare DR-008 and DR-049 for the inbox/archive
  boundary. The requirement for this outcome is incomplete in FR-043.

## Constraints

- **Observed · covered.** Human decisions gate interpretation and resolution.
  The checked instructions put the opening round before wiki writing and
  require an explicit yes before resolving a settled issue. External draft
  source text requires approval before an inbox write. Evidence: ordering
  check against SKILL.md and its references. Compare CON-001 and FR-057.
- **Observed · covered.** Wiki pages use the configured project language.
  The check matched the instruction to the wiki's English setting. Compare
  CON-005. Output language was not tested in a live Capture.
- **Observed · covered in architecture.** The stored original remains the
  evidence for provenance and digest checks. Two archive records resolved to
  originals with matching SHA-256 values. Compare DR-008 and DR-049.

## Quality hints

- **Read · covered as an objective; acceptance measure missing.** A human can
  retrieve the input and trace updated pages to it after capture. Evidence:
  bidirectional links, digest and archive steps in SKILL.md. The procedure
  yields specific traceability checks. See gap 2 for the measure of the
  overall interaction.

## Building blocks (level 1)

- **Read · covered.** The loop skills orchestrate human decisions and use the
  metamodel to turn accepted interpretations into typed, cross-linked wiki
  knowledge. Evidence: SKILL.md's type selection and page creation guidance.
  Compare BB-006, its use of BB-002 and FR-049. The archive is a persistent
  source boundary described by DR-008 and DR-049.

## Features

### Capture a source into the specification

**Read.** Recovered interaction at user-goal level. The surface syntax of
invocations, file layouts and commands are implementation evidence. Primary
actors are Business Analysts and Requirements Engineers (gap 1). The
whole Systems42 context is the candidate scope.

**Trigger and precondition.** A human asks to capture one source and can
identify or supply it. The specification provides its project rules.

**Main success scenario**

1. The human identifies a source in the inbox. The agent resolves it.
2. The agent raises questions about meaning, terminology and conflicts, one
   at a time. The human and agent settle a shared understanding before
   drafting wiki pages.
3. The agent records provenance, makes the content readable where necessary,
   and agrees with the human on the emphasis of the capture.
4. The agent integrates the resulting knowledge into typed pages, preferring
   updates to duplicates. It links the pages to each other and to their
   evidence.
5. The agent presents the remaining gaps in a closing round. It records
   the human's answers and incorporates decisions into the draft. It records
   unresolved gaps as linked Issues after giving the human a chance to answer.
6. The agent updates the index, archives the original with its source record
   pointing to it, and commits the completed capture as one unit.

**Extensions**

- **1a. Source is outside the inbox.** The agent presents the proposed
  source file and its origin. For a GitHub thread it asks how to handle
  comments. After approval it files the source as a separate unit and then
  starts the opening round. A request to file it for later ends after filing.
- **1b. Source is absent or ambiguous.** The agent offers the available
  matches and asks for a choice. For an already archived original it points
  to the existing source record and ends.
- **1c. External source cannot be obtained in full or approval is pending.**
  The agent asks for the missing material or waits for approval. The input
  stays outside the inbox until approval.
- **2a. A question remains unanswered.** Questions the human defers can be
  carried into the closing round. Drafting waits while the opening round
  still lacks the shared understanding needed for the capture.
- **3a. A revision-bound source includes a finding that has gone stale.**
  The agent compares it against current evidence and flags the difference
  before asking the human to decide.
- **4a. A requirement's type or place remains ambiguous.** The agent asks
  the human for the choice needed to proceed. If it touches a requirement
  whose delivery was implemented or partial, it warns the human that the
  implementation needs rechecking.
- **5a. A closing-round answer leaves an existing Issue unsettled.** The
  Issue stays open and can receive the new evidence. If an answer appears
  to settle it, the agent asks explicitly whether to resolve it.
- **6a. The capture cannot be completed after drafting begins.** The
  instructions describe the successful commit. Recovery of a partly
  completed capture is open (gap 3).

**Guarantees supported by the instructions.** Before the opening gate, no
wiki page is written and no Issue is filed. Unapproved external source text
stays outside the inbox. Contradictions await a human decision. On success
the archived original is unchanged, its provenance points to it and the
index exposes the changed pages. Minimal guarantees after a late failure
remain open.

Evidence: SKILL.md source resolution and steps 1–9, opening-round.md,
outside-the-inbox.md. Each branch above gives a candidate acceptance path.
This interaction is the level-1 capability, without child use cases.

## Cited requirement IDs

Checked the three skill files and resolved all explicit FR citations against
this wiki. FR-004 specifies hierarchy vocabulary, FR-019 specifies stereotype
inheritance, FR-023 specifies requirement stereotypes, and FR-005 specifies
requirement-to-building-block links. All four resolve and fit the text that
cites them. No wrong, foreign or dangling FR citation was found in scope.

## Comparison with the wiki

| Finding | Coverage |
|---|---|
| Source normalization, filing and cross-linking | **Covered** by FR-043; format priorities in FR-002 and transcripts in FR-014. |
| Source approval before filing and a file-only exit | **Covered** by FR-057; the activity diagram also shows both paths. |
| Opening and closing rounds | **Covered in outline** by FR-043 and DT-003, and preservation of gates is covered by FR-058. **Missing** from the main flow in ACT-001 and incomplete in FR-043 as to timing, exit conditions and deferred answers. |
| Contradictions and delivery warnings | **Covered** by the decision constraint and FR-033. The diagram shows the warning after filing; the skill points to the rule to warn before changing an already delivered FR. **In conflict** as to timing. |
| Source identity, inverse links, archive, index and successful commit | **Covered in part** by DR-008/DR-049 and repository evidence. **Missing** from the functional outcome of FR-043 and ACT-001. |
| Interrupted capture after drafting | **Missing**. The success path describes one capture commit; the evidence does not settle the failure guarantee. |

[#165](https://github.com/systems42-org/systems42/issues/165) remains a useful
trace for the work. Its original account predates the explicit opening and
closing rounds in the current wiki. This report supplies evidence for the
remaining gaps, especially archive and provenance.

## Delivery candidates

- **Read; candidate for criterion-level verification.** FR-043's core
  interaction looks implemented as an agent procedure. FR-057 already records
  delivery for the outside-inbox path. The core filing, questioning and
  archive interaction has no corresponding delivered story. After Capture
  establishes a use case and its acceptance paths, an Implement verification
  run can exercise them in a disposable fixture. Format-specific delivery
  cannot be inferred from the instruction to normalize input.

## Gaps

1. **Intent — primary actor.** The skill accepts a source supplied by a
   human. FR-043 lists several roles, and the activity diagram uses a generic
   Human lane. Which stakeholder in Systems42 owns the goal of incorporating
   a source into the specification? Existing pages that may apply are
   [Business Analysts](../wiki/stakeholders/STK-001-business-analysts.md) and
   [Requirements Engineers](../wiki/stakeholders/STK-002-requirements-engineers.md).
   **Answer:** Both Business Analysts and Requirements Engineers own this
   goal. The use-case metamodel has a single `primary-actor:` link; how to
   represent both roles on the eventual page remains a modeling choice.
2. **Intent — success measure.** The procedure defines a complete outcome
   and FR-043 has no success metric. How should the Capture use case measure
   whether it delivers enough value in practice? The existing
   [maintenance effort objective](../wiki/goals/GOAL-003-current-spec-at-near-zero-maintenance.md)
   may apply. **Open.**
3. **Intent — interrupted capture.** If the agent has made draft wiki edits
   and cannot finish, what should the human be able to rely on upon retry?
   FR-043 and the versioning outcome above do not settle whether recovery
   resumes the draft or restores the pre-run state. **Open.**
4. **Choice — requirement shape.** Model the goal as a sea-level use case
   on the existing FR-043 ID, or create a separate use case linked to FR-043.
   Recommend keeping FR-043 as the home of the interaction, with its current
   links and goal, and reviewing already delivered or cross-loop requirements
   individually before folding any of them into the flow. Existing pages
   that may apply are [FR-043](../wiki/functional-requirements/FR-043-capture-a-source.md)
   and [FR-057](../wiki/functional-requirements/FR-057-capture-a-source-that-is-not-yet-in-the-inbox.md).
   **Open.**
