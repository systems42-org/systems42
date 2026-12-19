---
title: Later evolution of Implement and Planning
author: Peter Gerstbach
date: 2026-10-31
origin: Codex discussion and reviews following the FR-013 implementation test
---

# Later evolution of Implement and Planning

Source: Peter Gerstbach initiated this direction after the FR-013 test. This
English synthesis preserves later proposals for a separate Capture. Phase 1 is
covered by [[implement-loop-phase-1-stabilization]] and can be captured first.
The complete chat, reviews and comparison attachments are not archived here.

The direction is incremental: persist planning within Implement, then extract
Planning when it is useful independently. Architecture coverage can grow in
parallel. Detailed designs and open questions below are deferred; this source
does not make them prerequisites for stabilizing or merging the initial loop.
Keep the Requirements Wiki authoritative and the method independent of a model
or harness. Reuse Inspect's requirement-quality checks when planning readiness.

## 1. Phase 2 — Persist planning within Implement

The outcome is a run that can be reviewed, resumed or handed over without
reconstructing the approved plan from chat. Start this phase when a real
resumption or handover need is documented; a failed attempt is not required.
The need is a trigger for implementation, not a reason to postpone capturing
the intended capability as a draft story.

This explicitly revisits a v1 exclusion:
[[SRC-013-implement-loop-definition|SRC-013]] deferred per-run change records,
and FR-029 currently excludes them. During Capture, describe the exclusion as
part of the current baseline, with the durable record planned by a deferred
child story. Change FR-030's operational criteria and the workflow when that
story is implemented. Before designing it, compare
`drafts/implement-merged.md` on `implement-drafts`; its larger design is useful
background, not a commitment to fingerprints, hooks or automation.

### One record per run

Begin with a single Markdown file containing:

- Selected requirements, criteria or flow steps and their source versions.
- Working branch, starting code revision and intended completion mode.
- Readiness findings, constraints, quality checks and blocking questions.
- Technical approach, architecture impact, scope boundaries and affected files.
- Small tasks, dependencies and verification methods.
- Plan revision number, date and human approval.
- Progress, deviations, criterion results, evidence and remaining limitations.

Preserve the approved plan while recording later discoveries. Use explicit
revision numbers and dates; Git hashes remain useful for code and requirement
versions but should not be the sole plan identity because history can be
rewritten. Recheck saved progress against the actual branch before resuming.

Explicitly permit creating the proposed planning record before implementation
approval. This is a narrow exception for the planning artifact, not permission
to change requirements, product documentation or code without their approvals.

A preferred location is
`_system/implementation/<FR-ID>/<date>-<run-name>.md`. The final location,
retention and commit policy remain open. `docs/implementation/` would currently
be exported into new projects, whereas the proposed `_system/` directory is
outside the product allow-list. Verify export, sync and harvest behavior when
introducing it. Records are project-owned; reusable templates are method.

A new wiki type is not required initially. Split the file only when actual use
justifies it. Logs and PR descriptions should reference the record rather than
maintaining competing copies.

### Tasks and evidence

Use local task IDs such as `T001`, simple Markdown checkboxes, relevant files,
prerequisites and a stated check. Map tasks to criteria or flow steps: one
criterion may need several tasks, and one task may support several criteria.

Group work into small verifiable results, keeping relevant tests and
documentation close to implementation. Check integration at the end. Use
appropriate tests or review; mandatory TDD for every deliverable is not part of
this proposal. Mark tasks complete only after their work and checks finish.
Keep a separate criterion-result table; completed tasks alone never set
`delivery: implemented`.

Validate the record on a real requirement, preferably one changing an existing
Building Block, and assess whether review and continuation become easier.

## 2. Phase 3 — Separate Planning and Implement

Introduce `planning` when a real case needs planning without immediate
implementation, such as comparing architecture alternatives or building later.
Execution handover alone may already work with the Phase 2 record. Extract
proven responsibilities rather than creating a competing planning process.

**Planning** reads requirements and architecture, assesses readiness, routes
blocking questions to Clarify, develops the approach and alternatives, proposes
architecture changes, and derives tasks and checks. It presents a coherent
result for human approval.

**Implement** checks the approved plan against current requirements and code,
executes and verifies tasks, maintains evidence, compares the result with the
intended architecture, and records delivery. Material deviations return to
planning and renewed approval; ordinary file-level adjustments remain within
the plan. An unchanged valid approval does not need to be repeated. Missing
or stale plans need a clear route back to Planning.

## 3. Architecture is both input and output

This continues [[FR-008-use-architecture-information-in-code-generation-and-planning|FR-008]]
and [[FR-006-architecture-documentation-arc42|FR-006]]. Every plan considers
architecture proportionally. A small run may need one reasoned statement that
it realizes an existing design. Expand only the affected areas: solution
strategy, blocks and interfaces, runtime interactions, deployment, crosscutting
concepts, decisions and shared requirements content.

Distinguish reuse, extension, new design, no effect, and **already designed,
now being realized**. FR-013 illustrates the last case:
[[BB-001-dashboard|BB-001]] already describes per-viewer presentation controls.
The implementation needs checking against that design even if no architecture
change is required.

Describe concrete changes instead of adding a vague task to update
architecture. A module is not automatically a Building Block. Keep assignment
(`concerns`) distinct from rationale (`drivers`), and create a Decision Record
only under the existing decision rules. Context and white-box diagrams remain
projections from canonical edges.

Keep plan-generated proposals in the planning result until approval, then
apply agreed wiki changes under Capture/grilling and review conventions.
Independently captured architecture sessions can already have produced pages
before any implementation plan. Reconcile this timing with FR-008's current
criterion that updates the Building Block View as part of planning. Its
code-placement criterion is not contradicted merely because modules and blocks
are different units.

Verify an existing design against its documented responsibilities, interfaces
and applicable drivers. Do not silently rewrite stakeholder intent to match
the code; ask about material deviations and obtain an approved design change.

### Intent and delivery

The agreed direction is that Building Blocks may exist on `main` without being
built. Their pages describe intent and can originate in stakeholder sessions.
Neither `main` nor page maturity proves realization.

Architecture should gain the same delivery-tracking approach as FRs: checked
state, Git baseline and drift detection. Absence means no record, not unbuilt.
A later change to checked architecture should expose drift. This need exists
as soon as architecture is captured, independently of the Planning skill.

Start by examining Building Blocks, potentially verifying BB-001. Before schema
support exists, record evidence and limitations in the run's available evidence
location, not unsupported fields. Extending delivery requires changes to the
applicable requirements, metamodel, templates, lint, checker and projections,
with the review and Decision Record treatment required for type-meaning changes.
It is not a prerequisite for Phase 1.

Open details are eligible types and states, the verification standard for a
block without acceptance criteria, and relationships between block and FR
delivery. Do not infer either from the other without an agreed rule or assume
that a Decision Record has the same notion of being built.

Extend arc42 support incrementally under
[[CON-004-architecture-documented-with-arc42|CON-004]], when real work needs
another view. Reuse Commons content shared with req42. Supported types can be
updated directly through the established workflows; describe unsupported views
as needs in the plan until their types are introduced deliberately.

## 4. Capture the later capabilities incrementally

When this source is selected for Capture, create or update stories for the
actual capabilities, with acceptance criteria and dependencies. Add the durable
record under FR-029 and an independent-Planning requirement linked to FR-008
and the record capability. Capture the architecture-delivery direction with
its unresolved model details. These are capabilities, not pages named after
phase numbers. Draft capture does not require immediate implementation.

A later story may replace an earlier approach: durable records can replace
PR-only evidence storage, and Planning can take responsibilities from Implement.
State what is replaced and retained, distinguish the current baseline from the
future target, and reconcile earlier requirements when the successor is built.
Preserve IDs, history and the normal human approval rules.

At this later Capture, amend FR-029's exclusion to describe the current baseline
and planned child story together. Mark deferred stories with a short note and
prerequisites, also referenced from FR-029; settle the convention in the closing
round. Do not repurpose `release:` or add fields without deciding their meaning.
A new Roadmap type is unnecessary for this sequence; the coverage question in
[[ISS-005-req42-assets-and-teams-excluded-without-rationale|ISS-005]] remains
separate. Normal schema, review and publication rules apply.

## 5. Deferred experiments

Later, test cheaper subagents for narrow research or well-specified tasks, and
fresh reviewers for independent checks. Give each a bounded context, allowed
files and expected result. Coordinate edits; different files alone do not make
work independent. Compare total effort, elapsed time, observable cost, rework
and defects. The main agent retains responsibility for integration and the
report. Keep model configuration outside the generic method where possible.

Independent verification was deferred by SRC-013 and excluded in FR-029; adopt
it through an explicit scope change when justified. It is not a Phase 1 gate.

After the record format proves useful, consider machine-readable progress and
dashboard views derived from one authoritative task list. A parser must handle
examples, code blocks, comments and unfamiliar markers without silently losing
open work. Progress still does not establish correctness. These experiments
remain in this source until selected for further requirements work.

The supplied Spec Kit/OpenSpec comparison inspired concrete tasks, dependencies,
small verifiable groups and derived progress, not a replacement requirements
structure. It describes instructions at pinned revisions, not measured agent
performance, and is not yet archived as a separate raw source.

## 6. Details to settle before the relevant implementation

- Record location, revision/approval convention, retention and commit policy.
- Architecture-delivery types, verification standard and dependency rules.
- The visible convention for deferred stories and their prerequisites.

Ask the human before turning unresolved questions into Issues. Preserve
captured originals and use the existing wiki workflows for subsequent changes.
