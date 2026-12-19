---
title: Stabilize Implement after the FR-013 test
author: Peter Gerstbach
date: 2026-10-31
origin: Codex discussion and reviews of the FR-013 implementation test
---

# Stabilize Implement after the FR-013 test

Source: Peter Gerstbach initiated this proposal after the first practical
Implement test, [[FR-013-hide-cross-references-and-metadata|FR-013]]. This English
synthesis records the proposed Phase 1 improvements for a separate Capture.
The complete chat and review attachments are not archived in the repository.

## Goal and scope

Make the existing Implement loop reliable through small, observed improvements.
Preserve its bounded scope, concrete plan approval, criterion-level evidence
and notation-specific delivery rules. These safeguards already exist in
[[FR-030-approve-and-build-a-requirement-slice|FR-030]] and
[[FR-031-track-requirement-delivery|FR-031]]; do not introduce them a second time.

This source covers Phase 1 only. Durable plan records, a separate Planning
skill, architecture delivery and agent experiments are retained in
[[implement-loop-later-phases]] for later Capture. Capturing this source should
not require settling those designs or creating their requirements now.
Note that overlapping source during grilling, but leave it uncaptured; the
Phase 1 provenance record should state this boundary.

## Inspect and implementation readiness

Inspect already checks requirement quality: contradictions, missing content,
links and provenance, [[INVEST]], measurable quality requirements, notation
conformance and coverage gaps. See [[FR-016-spec-inspection|FR-016]],
[[ACT-002-inspect|ACT-002]] and `_system/workflows/inspect.md`. These checks help
establish whether a requirement is understandable, consistent and testable.
Story-criterion testability is covered through INVEST and notation conformance;
the explicitly named untestability check currently concerns quality requirements.

Ordinary Inspect can write Issues and log entries, apply mechanical fixes and,
under ACT-002 and the Implement branch, mark delivery outdated. It also includes
whole-wiki checks and has no defined read-only, run-scoped mode. Reusing its
checks before approval therefore requires the explicit change in point 6;
calling the ordinary workflow unchanged would not satisfy that boundary.

Run-specific readiness still needs the selected criteria or flow steps,
relevant open Issues, applicable architecture, quality requirements and
constraints, an executable verification approach, and a human-approved plan.
A non-blocking question about an unselected extension need not stop a slice.
Page maturity alone does not decide readiness. A new Inspect engine, persistent
readiness status or additional schema field is not required.

## Proposed changes

1. **Explicit completion variants.** FR-030 prescribes a branch name and PR;
   FR-031 and [[ACT-004-implement|ACT-004]] also assume PR completion, while
   [[FR-029-implement-requirements|FR-029]] measures Implement PRs. Keep these
   defaults, but let the approved plan select an experiment branch, local
   completion and another integration target. Align criteria, metric, activity
   and workflow. Delivery on an experiment branch describes that branch, not
   delivery to `main`. The FR-013 experiment was authorized, but this variant
   was not covered by the written product criteria.
2. **Requirements preserve behavioral clarifications.** Put agreed
   interpretations into the criteria before the final delivery baseline. The
   FR-013 plan covered hiding headers, sources, relations and hierarchy, while
   its criteria still mention mainly brackets, IDs and a filter. The approval
   was present, but the requirement does not fully preserve the interpretation
   or the product term Reading mode. Such edits need human approval and the
   existing delivery-drift procedure.
3. **Separate run checks from release checks.** State which quality checks
   belong to the run, which are required before release, and what blocks the
   selected scope. [[QR-004-current-browser-support|QR-004]] requires a manual
   browser matrix before release; Chromium and an emulated viewport do not
   establish it. Outstanding release verification is not automatically an
   implementation defect. Required immediate checks must not silently be
   deferred.
4. **Read relevant architecture.** Include linked Building Blocks, relevant
   Decision Records and architecture constraints before planning. FR-013
   concerns BB-001, but its evidence does not demonstrate this review. Missing
   evidence does not prove that architecture was never read.
5. **Establish how checks will run.** During readiness, identify the command or
   review procedure, environment and prerequisites for each selected criterion.
   Resolve unavailable checks explicitly instead of discovering them late or
   substituting unrelated passing tests.
6. **Reuse a scoped, read-only inspection.** Implement requests inspection of
   the selected requirement and its directly linked context, using relevant
   page-level checks: contradictions, anchor and notation conformance, broken
   links and testability, supported by metamodel lint. Include applicable
   Issues linked to the scope, including links from an Issue to the requirement.
   Align FR-030's "every open Issue" wording with this scope rather than listing
   the whole wiki's Issues. Make any further context needed for the existing
   architecture and constraint checks explicit. The inspection files no Issues,
   writes no log, applies no fixes and changes no delivery state. Put findings
   in the readiness assessment; route blocking questions to Clarify and let the
   human decide how to handle the others. Add the mode to Inspect and the
   corresponding exception to ACT-002's normal output. Metamodel lint currently
   runs across the repository; separate relevant findings from unrelated ones
   instead of claiming it already has a page-scoped command.

Inspect's quality findings support these steps; the approved plan still records
what the selected run will build and verify. Changes to criteria, behavior,
dependencies or removed behavior need renewed approval; file-list changes alone
do not.

## Capture and validation

Capture on updated `main`, including the existing FR-031 and GLO-023 amendments
transferred from the Implement branch. Inspect remaining branch differences
before changing requirements. Extend FR-030/FR-031, FR-029's metric and ACT-004
as needed; reconcile Inspect responsibilities with FR-016/ACT-002 where needed.
Review the resulting requirement diff before committing it.

Implement the bounded fixes through an approved plan, reconcile PR #30 with
`main`, and keep delivery backfills with their implementation. The FR-013
product experiment remains a separate decision. Normal review and publication
rules apply; this source is not authorization to publish.

Conduct a second real run and resolve blocking process problems before closing
Phase 1. Prefer a meaningful use-case slice where suitable, exercising partial
delivery, slice trailers and applicable refining-story rules. Do not invent a
use case only for the test. Non-blocking improvement ideas can remain later work.
The second run gates Phase 2, not the merge of PR #30: the initial capability
and fixes may reach `main` first and be tested there.

## Questions for Capture

- Confirm the scoped, read-only inspection contract and its acceptance checks,
  including no writes and handling of relevant existing Issues.
- What are the minimal acceptance criteria for these fixes and a suitable
  second real test?

Ask the human before filing Issues. Keep maturity, task progress, evidence and
delivery distinct, and preserve the archived source originals.
