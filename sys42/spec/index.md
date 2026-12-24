# Index

Content catalog, one line per page, grouped by type. The agent updates this on
every capture (the `sys42-capture` skill, step 7).

## Domain terms

- [DT-001](wiki/domain-terms/DT-001-living-spec.md) — Living Spec: the spec as single source of truth that stays current as sources arrive; code sync optional. `agreed: false`.
- [DT-002](wiki/domain-terms/DT-002-starter-kit.md) — Starter Kit: the versioned Systems42 method and empty wiki with a compatible dashboard release. `agreed: false`.
- [DT-003](wiki/domain-terms/DT-003-capture.md) — Capture: the loop in which humans supply raw input and the AI fills the spec. draft.
- [DT-004](wiki/domain-terms/DT-004-inspect.md) — Inspect: the loop in which the AI checks the spec against its rules and files findings as Issues. draft.
- [DT-005](wiki/domain-terms/DT-005-decision-record.md) — Decision record: a recorded decision of kind architecture, business or undefined. draft.
- [DT-006](wiki/domain-terms/DT-006-building-block.md) — Building block: arc42 static structural unit (section 5), refined level by level; block codes belong to the proposed numbering scheme and are currently unset on Dashboard. draft.
- [DT-007](wiki/domain-terms/DT-007-building-block-level.md) — Building-block level: arc42 tree depth; distinct from stereotype-defined requirement levels. draft.
- [DT-008](wiki/domain-terms/DT-008-req42-section.md) — req42 section: one of req42's 12 chapters; never called "building block". draft.
- [DT-009](wiki/domain-terms/DT-009-goal-level.md) — Goal level: Cockburn's cloud/kite/sea/fish/clam; use-case stereotype currently uses kite/sea/fish. draft.
- [DT-010](wiki/domain-terms/DT-010-scope-building-block.md) — Use-case scope: exactly one building block or the context for the whole system. draft.
- [DT-011](wiki/domain-terms/DT-011-backlog-axis.md) — Backlog axis: FR refinement through `parent:` links; the stereotype supplies the ordered level vocabulary. draft.
- [DT-012](wiki/domain-terms/DT-012-sub-index.md) — Sub-index: generated per-building-block catalog nested under the root index. draft.
- [DT-013](wiki/domain-terms/DT-013-requirement-stereotype.md) — Requirement stereotype: writing form and ordered levels for an FR; canonical term (formerly “requirement notation”), with “requirements schema” as synonym. draft.
- [DT-015](wiki/domain-terms/DT-015-requirements-schema.md) — Requirements schema: synonym of [[DT-013-requirement-stereotype|requirement stereotype]]; retain for existing links. draft.
- [DT-016](wiki/domain-terms/DT-016-ears-requirement.md) — EARS requirement: one testable sentence in one of five EARS patterns; obligation in the sentence, priority separate. draft.
- [DT-017](wiki/domain-terms/DT-017-report-brief.md) — Report brief: an information need described by purpose, audience and content. draft.
- [DT-019](wiki/domain-terms/DT-019-metric-definition.md) — Metric definition: what one figure means and how it is computed; calculation rule and worked example mandatory. draft.
- [DT-020](wiki/domain-terms/DT-020-resolve.md) — Resolve (formerly Clarify): the human-driven third loop; pick an Issue, discuss with the AI, update the spec or its rules. draft.
- [DT-021](wiki/domain-terms/DT-021-implement-loop.md) — Implement loop: human-selected requirement → approved plan → deliverable with checked evidence. draft.
- [DT-022](wiki/domain-terms/DT-022-delivery-status.md) — Delivery status: direct implementation state of an FR, separate from page maturity. draft.
- [DT-023](wiki/domain-terms/DT-023-implementation-baseline.md) — Implementation baseline: latest active-delivery Git baseline; an outdated transition preserves it. draft.
- [DT-024](wiki/domain-terms/DT-024-use-case-slice.md) — Use-case slice: part of a use-case flow implemented and checked in one run. draft.
- [DT-025](wiki/domain-terms/DT-025-recover-loop.md) — Recover loop (alias Archeology): the fifth loop; existing code at a fixed revision → top-down abstractions, evidence and gaps in a report for Capture. draft.
- [DT-026](wiki/domain-terms/DT-026-abstraction.md) — Abstraction: a capability, boundary, building block or quality the code implements but never names; the opposite of duplicating code. draft.
- [DT-027](wiki/domain-terms/DT-027-metamodel.md) — Metamodel: the method's types, relations, frameworks and stereotypes, one page each, with the page templates. `agreed: false`.
- [DT-028](wiki/domain-terms/DT-028-rule.md) — Rule: a check Inspect runs against the spec, declared in the metamodel; not a constraint. `agreed: false`.
- [DT-029](wiki/domain-terms/DT-029-specification-wiki.md) — Specification wiki: the folder structure that holds a living spec with its method; what an install creates. `agreed: false`.
- [DT-031](wiki/domain-terms/DT-031-semantic-anchor.md) — Semantic anchor: a well-known methodological standard cited by name instead of restated (concept by Ralf D. Müller). `agreed: false`.
- [DT-033](wiki/domain-terms/DT-033-skill.md) — Skill: a packaged procedure an agent loads by name; one `sys42-<loop>` skill per loop. `agreed: false`.
- [DT-034](wiki/domain-terms/DT-034-projection.md) — Projection: a view computed from typed pages and links, never stored. `agreed: false`.
- [DT-035](wiki/domain-terms/DT-035-page-template.md) — Page template: the skeleton of a new page for one type or stereotype in one language. `agreed: false`.
- [DT-036](wiki/domain-terms/DT-036-project-convention.md) — Project convention: a project's own rule in its conventions file, adds to the schema. `agreed: false`.
- [DT-037](wiki/domain-terms/DT-037-home-repository.md) — Home repository: the one repository that holds a system's living spec, may hold code too; distinct from code repositories. `agreed: false`.
- [DT-038](wiki/domain-terms/DT-038-inbox.md) — Inbox: the folder in which a human puts a source that awaits Capture; alias `raw`. `agreed: false`.
- [DT-039](wiki/domain-terms/DT-039-archive.md) — Archive: the folder that keeps the originals of captured sources and their source records. `agreed: false`.
- [DT-040](wiki/domain-terms/DT-040-primary-actor.md) — Primary actor: the one stakeholder, external interface or building block whose goal a use case is. `agreed: false`.
- [DT-041](wiki/domain-terms/DT-041-supporting-actor.md) — Supporting actor: an actor outside the scope that provides a service to it in a use case; alias secondary actor. `agreed: false`.

## Goals

- [GOAL-001](wiki/goals/GOAL-001-systems42-vision.md) — Systems42 Vision (stereotype: vision). Faster product delivery with AI via spec-driven development, for IT management + analysts/REs/architects, vibe coders (power users) and people new to code.
- [GOAL-007](wiki/goals/GOAL-007-faster-product-delivery-with-ai.md) — Faster product delivery with AI (objective, **most prominent**). Metric: lead time from agreed requirement to shipped feature.
- [GOAL-002](wiki/goals/GOAL-002-reliable-specifications-faster.md) — Reliable specifications, produced faster (objective). Metric: time to a review-ready spec.
- [GOAL-003](wiki/goals/GOAL-003-current-spec-at-near-zero-maintenance.md) — Current specification at near-zero maintenance cost (objective). Metric: human effort per captured source.
- [GOAL-004](wiki/goals/GOAL-004-spec-and-code-in-sync.md) — Specification and code in sync (objective). Metric: spec-first ratio. Carries an unverified assumption.
- [GOAL-005](wiki/goals/GOAL-005-fast-adoption.md) — Fast adoption by new users (objective). Metric: time to first captured source, target ≤ 5 min.
- [GOAL-006](wiki/goals/GOAL-006-predictable-change-effort.md) — Predictable change effort for long-lived products (objective). Metric: estimate-vs-actual deviation for changes.

## Stakeholders

- [STK-001](wiki/stakeholders/STK-001-business-analysts.md) — Business Analysts. influence: medium, interest: high.
- [STK-002](wiki/stakeholders/STK-002-requirements-engineers.md) — Requirements Engineers. influence: high, interest: high.
- [STK-003](wiki/stakeholders/STK-003-product-owners.md) — Product Owners. influence: high, interest: high.
- [STK-004](wiki/stakeholders/STK-004-software-system-architects.md) — Software/System Architects (merged from two source entries). influence: high, interest: medium.
- [STK-005](wiki/stakeholders/STK-005-development-teams.md) — Development Teams. influence: medium, interest: high.
- [STK-006](wiki/stakeholders/STK-006-it-management.md) — IT Management. influence: high, interest: medium.
- [STK-007](wiki/stakeholders/STK-007-subject-matter-experts.md) — Subject Matter Experts: read and review the spec without a developer background. influence: medium, interest: high.
- [STK-008](wiki/stakeholders/STK-008-founders-and-maintainers.md) — Founders and maintainers (Starke, Hruschka, Gerstbach). influence: high, interest: high. Not a goal beneficiary.
- [STK-009](wiki/stakeholders/STK-009-workshop-facilitator.md) — Workshop facilitator: runs a workshop and the shared dashboard; often the same person as a BA/RE. influence: medium, interest: high.
- [STK-010](wiki/stakeholders/STK-010-people-new-to-code.md) — People new to code: a system in mind, no code, Git or coding agents yet. influence: low, interest: medium.
- [STK-011](wiki/stakeholders/STK-011-power-users.md) — Power users (key users): domain experts who build with AI agents ad hoc (vibe coding). influence: medium, interest: high.

## Context

- [CTX-001](wiki/context/CTX-001-systems42-scope.md) — Systems42 scope: Starter Kit and installation tools on GitHub Releases, Users Guide and examples. Training and consulting are out of scope.

## External interfaces

## Diagrams

- [ACT-001](wiki/diagrams/ACT-001-capture.md) — Capture raw input into the spec: activity diagram marked for replacement by a view derived from FR-043. draft.
- [ACT-002](wiki/diagrams/ACT-002-inspect.md) — Inspect the spec against its rules: PlantUML activity diagram, check → findings become Issues → delivery drift. draft.
- [ACT-003](wiki/diagrams/ACT-003-resolve.md) — Resolve open Issues and update the spec: PlantUML activity diagram, dashboard → human picks and discusses an Issue → AI updates as decided; the Issue ends resolved, in-progress or wontfix. draft.
- [ACT-004](wiki/diagrams/ACT-004-implement.md) — Implement a functional requirement: PlantUML activity diagram, human selects → readiness and plan → approved build → evidence and PR. draft.
- [ACT-005](wiki/diagrams/ACT-005-recover.md) — Recover a specification from existing code: PlantUML activity diagram, human names scope → pinned revision → top-down → report and closing round → Capture. draft.

## Functional requirements

- [FR-001](wiki/functional-requirements/FR-001-order-objectives-by-importance.md) — Order objectives by importance (story, Should).
- [FR-002](wiki/functional-requirements/FR-002-multi-format-source-capture.md) — Capture a source in the format it arrives in (feature, Must; text Must, graphics/slides Should, audio Could).
- [FR-003](wiki/functional-requirements/FR-003-configurable-requirements-hierarchy.md) — Structure requirements as a hierarchy in the team's vocabulary (feature, Must; the stereotype supplies levels; parent graph may skip levels; DR-038 records the selected model).
- [FR-004](wiki/functional-requirements/FR-004-choose-the-hierarchy-vocabulary-per-project.md) — Choose project stereotype (story, Must; default Agile, explicit per-FR override allowed; parent FR-003).
- [FR-005](wiki/functional-requirements/FR-005-link-a-requirement-to-a-building-block.md) — Link requirements and Building Blocks through distinct `concerns` and `drives` relations (story, Must; parents FR-003 and FR-006; no delivery recorded yet).
- [FR-006](wiki/functional-requirements/FR-006-architecture-documentation-arc42.md) — Document the architecture with arc42: content types and schema (feature, Must).
- [FR-007](wiki/functional-requirements/FR-007-record-the-level-1-building-block-view.md) — Record the level-1 building block view (story, Must, implemented; parent FR-006).
- [FR-008](wiki/functional-requirements/FR-008-use-architecture-information-in-code-generation-and-planning.md) — Use architecture information in code generation and planning (story, Could; parent FR-006).
- [FR-009](wiki/functional-requirements/FR-009-decision-records.md) — Record decisions in one place: one type, kind architecture/business/undefined, with a rule for what counts as a decision (feature, Should; **built** 2026-10-17, DR-034).
- [FR-010](wiki/functional-requirements/FR-010-requirements-dashboard.md) — Browse the wiki in a dashboard (feature, Must; the product-level statement, driver of BB-001; the dashboard's own requirements are in systems42-dashboard).
- [FR-014](wiki/functional-requirements/FR-014-capture-a-meeting-transcript.md) — Capture a meeting transcript (story, Should, implemented; parent FR-043).
- [FR-015](wiki/functional-requirements/FR-015-prepare-and-redact-a-meeting-source-before-it-enters-raw.md) — Redact a meeting source before capture (story, Won't; idea).
- [FR-016](wiki/functional-requirements/FR-016-spec-inspection.md) — Inspect the spec against its rules (feature, Should).
- [FR-017](wiki/functional-requirements/FR-017-define-consistency-rules-as-checkable-guardrails.md) — Define consistency rules (story, Could; parent FR-016).
- [FR-018](wiki/functional-requirements/FR-018-suggest-related-requirements.md) — Suggest related requirements (story, Could; parent FR-016).
- [FR-019](wiki/functional-requirements/FR-019-inherit-the-stereotype-from-the-parent-requirement.md) — Inherit the stereotype and the next lower level from the parent requirement; ask when parents conflict (story, Could; parent FR-003).
- [FR-020](wiki/functional-requirements/FR-020-block-scoped-requirement-ids.md) — Block-scoped requirement IDs, `FR-DASH-001` (feature, Should). deprecated 2026-12-02 (ISS-017).
- [FR-021](wiki/functional-requirements/FR-021-move-a-requirement-to-another-building-block.md) — Move a requirement to another building block, atomic and deterministic (story, Should; parent FR-020). deprecated 2026-12-02 (ISS-017).
- [FR-022](wiki/functional-requirements/FR-022-hierarchical-sub-indexes.md) — Hierarchical sub-indexes, generated from frontmatter (feature, Should).
- [FR-023](wiki/functional-requirements/FR-023-requirements-schemas.md) — Requirement stereotypes: Agile, use-case, EARS, prose, report brief; each defines levels and form, with explicit per-FR override (feature, Should).
- [FR-024](wiki/functional-requirements/FR-024-write-requirements-as-cockburn-style-use-cases.md) — Write requirements with the Cockburn use-case stereotype (`kite`, `sea`, `fish`; new IDs use FR prefix; story, Should).
- [FR-025](wiki/functional-requirements/FR-025-write-requirements-as-ears-sentences.md) — Write requirements with the EARS stereotype (story, Should; parent FR-023).
- [FR-026](wiki/functional-requirements/FR-026-write-requirements-in-prose-with-acceptance-criteria.md) — Write requirements with the prose stereotype with acceptance criteria (story, Could; parent FR-023).
- [FR-027](wiki/functional-requirements/FR-027-specify-an-information-need-as-report-brief-and-metric-definitions.md) — Specify information needs with the report-brief stereotype, with metric definitions (story, Could; parent FR-023).
- [FR-028](wiki/functional-requirements/FR-028-resolve-open-issues-with-the-ai.md) — Resolve an open Issue (feature, Should).
- [FR-029](wiki/functional-requirements/FR-029-implement-requirements.md) — Implement requirements (feature, Should; approved, traceable implementation loop).
- [FR-030](wiki/functional-requirements/FR-030-approve-and-build-a-requirement-slice.md) — Approve and build a requirement slice (story, Should; parent FR-029).
- [FR-031](wiki/functional-requirements/FR-031-track-requirement-delivery.md) — Track requirement delivery (story, Should; active Git baseline preserved through drift; use-case delivery checks refining stories; parent FR-029).
- [FR-032](wiki/functional-requirements/FR-032-detect-requirement-drift.md) — Detect requirement drift (story, Should; Inspect marks changed pages outdated, but not for a moved folder in a link; parent FR-029).
- [FR-033](wiki/functional-requirements/FR-033-warn-on-changes-to-delivered-requirements.md) — Warn on changes to delivered requirements (story, Should; Capture and Resolve; parent FR-029).
- [FR-035](wiki/functional-requirements/FR-035-recover-requirements-and-architecture-from-existing-code.md) — Recover requirements and architecture from existing code (feature, Should; the Recover loop; goals GOAL-004, GOAL-006).
- [FR-036](wiki/functional-requirements/FR-036-recover-a-scope-into-a-recovery-report.md) — Recover a scope into a recovery report (story, Should; level 1 by default, one level deeper for a named element; abstractions, evidence labels, observed checks, cited IDs; parent FR-035).
- [FR-038](wiki/functional-requirements/FR-038-answer-recovery-gaps-in-a-closing-round.md) — Answer recovery gaps in a closing round (story, Should; answers go into the report; parent FR-035).
- [FR-039](wiki/functional-requirements/FR-039-verify-the-delivery-of-a-story-that-is-already-built.md) — Verify the delivery of a story that is already built (story, Should; verify run: human selects, criteria checked, human confirms, commit to `main`; parent FR-029).
- [FR-040](wiki/functional-requirements/FR-040-evolve-the-method.md) — Evolve the method (epic, Must, enabler; maintainers change the method and deliver it to derived projects).
- [FR-041](wiki/functional-requirements/FR-041-check-the-metamodel-for-consistency.md) — Check the metamodel for consistency (story, Must; parent FR-040).
- [FR-042](wiki/functional-requirements/FR-042-carry-method-changes-into-derived-projects.md) — Carry method changes into derived projects through the maintainer workflows (story, Must; parent FR-040).
- [FR-043](wiki/functional-requirements/FR-043-capture-a-source.md) — Capture a source (sea-level use case, Must, implemented; source approval, integration, closing round, provenance and archive).
- [FR-044](wiki/functional-requirements/FR-044-record-project-resources-and-teams.md) — Record project resources and teams in R4 (Resources & Teams) (story, Must, implemented; parent FR-045).
- [FR-045](wiki/functional-requirements/FR-045-requirements-documentation-req42.md) — Requirements documentation (req42) in the same specification as architecture (feature).
- [FR-046](wiki/functional-requirements/FR-046-apply-project-specific-conventions.md) — Apply project-specific conventions (story, Should; parent FR-040).
- [FR-047](wiki/functional-requirements/FR-047-offer-a-shared-skill-retrospective-in-meta.md) — Offer a shared skill retrospective in Meta (story, Should; parent FR-040).
- [FR-048](wiki/functional-requirements/FR-048-record-roadmap-entries.md) — Record roadmap entries in R5 (Roadmap) (story, Must; parent FR-045).
- [FR-049](wiki/functional-requirements/FR-049-keep-each-loop-s-procedure-in-one-skill.md) — Keep each loop's procedure in one skill (story, Should; a skill per loop, no duplicated steps; parent FR-040).
- [FR-050](wiki/functional-requirements/FR-050-install-systems42-into-a-repository.md) — Install Systems42 into a repository (feature, Must; four independent launch routes and shared repository criteria).
- [FR-051](wiki/functional-requirements/FR-051-install-systems42-into-an-empty-repository.md) — Install Systems42 into an empty repository and make Bootstrap ready once prerequisites are met (story, Must; parent FR-050).
- [FR-052](wiki/functional-requirements/FR-052-install-systems42-into-an-existing-repository-without-changi.md) — Install Systems42 into an existing repository, preserve project files and stop at conflicts before writing (story, Must; parent FR-050).
- [FR-053](wiki/functional-requirements/FR-053-name-the-code-repositories-a-spec-covers.md) — Name the code repositories a spec covers (story, Should; parent FR-050; DR-048).
- [FR-054](wiki/functional-requirements/FR-054-name-the-code-repository-of-a-delivery.md) — Name the code repository of a delivery (story, Could; mechanism open; parent FR-029).
- [FR-056](wiki/functional-requirements/FR-056-keep-every-skill-loadable-by-its-harness.md) — Keep every skill loadable by its harness (story, Should; `make test` checks skill names and descriptions against the Agent Skills spec; parent FR-040).
- [FR-057](wiki/functional-requirements/FR-057-capture-a-source-that-is-not-yet-in-the-inbox.md) — File a source for capture (sea-level use case, Should, implemented; review, approve and file a source for Capture now or later).
- [FR-058](wiki/functional-requirements/FR-058-run-several-loops-from-one-request.md) — Run several loops from one request (story, Should; every loop keeps its gates, "short" shortens only the questions).
- [FR-059](wiki/functional-requirements/FR-059-start-implement-from-a-roadmap-entry-or-building-block.md) — Start Implement from a roadmap entry or building block (story, Should; proposes the open requirements behind it, delivered in one run; parent FR-029).
- [FR-060](wiki/functional-requirements/FR-060-install-systems42-from-a-source-checkout.md) — Install Systems42 from a source checkout with the new-project skill (story, Must; parent FR-050).
- [FR-061](wiki/functional-requirements/FR-061-start-systems42-from-a-release-zip.md) — Start Systems42 from a ready-to-extract release ZIP (story, Must; parent FR-050).
- [FR-062](wiki/functional-requirements/FR-062-install-systems42-through-a-setup-skill.md) — Install a selected release through a setup skill that verifies the downloaded installer and ZIP (story, Must; parent FR-050).
- [FR-063](wiki/functional-requirements/FR-063-install-systems42-from-the-terminal.md) — Install a release into a Git repository from the terminal (story, Must; parent FR-050).
- [FR-064](wiki/functional-requirements/FR-064-update-an-installed-starter-kit.md) — Update an installed Starter Kit to another release, preserving project work and dashboard overrides (story, Must; parent FR-040).
- [FR-066](wiki/functional-requirements/FR-066-migrate-project-files-when-the-metamodel-changes.md) — `update` runs the migration steps between the installed and the target metamodel version before it updates the Systems42 files (story, Must; parent FR-040).
- [FR-067](wiki/functional-requirements/FR-067-lint-sends-an-outdated-project-to-update.md) — Lint sends an outdated project to `update` instead of explaining each renamed field, folder or setting (story, Should; parent FR-040).
- [FR-068](wiki/functional-requirements/FR-068-name-the-actors-and-the-scope-of-a-use-case-in-fields.md) — Name the actors and the scope of a use case in fields: `supporting-actors:`, wider `primary-actor:`, and `use-case-scope:` in place of `scope-building-block:` (story, Should; parent FR-023).
- [FR-069](wiki/functional-requirements/FR-069-see-who-uses-a-system-and-for-what-in-a-use-case-diagram.md) — See who uses a system, and for what, in a use case diagram computed per scope (story, Should; parent FR-023).
- [FR-065](wiki/functional-requirements/FR-065-start-the-dashboard-tested-with-the-starter-kit.md) — Start the configured dashboard and update it independently to the newest compatible release (story, Must; parent FR-010).

## Quality requirements

- [QR-001](wiki/quality-requirements/QR-001-model-independence.md) — Model independence (flexible; reference set: 2 frontier models, 1 local LLM). testable: true.
- [QR-002](wiki/quality-requirements/QR-002-harness-independence.md) — Harness independence (flexible; no step depends on one harness; must pass: Claude Code, Codex, OpenCode). testable: true.
- [QR-003](wiki/quality-requirements/QR-003-sub-index-navigability.md) — Sub-index navigability (maintainable, usable; ≤ 2 reads from root, ≤ ~100 entries per sub-index). testable: true.
- [QR-005](wiki/quality-requirements/QR-005-the-brand-is-legible.md) — The brand is legible (usable; text ≥ 4.5:1, logo and favicon strands ≥ 3:1, WCAG 2.2). testable: true.
- [QR-006](wiki/quality-requirements/QR-006-every-fact-in-one-place.md) — Every fact in one place (maintainable; each fact stated once, forgotten files named). testable: true.
- [QR-007](wiki/quality-requirements/QR-007-understandable-for-maintainers.md) — Understandable for maintainers (maintainable; ≤ 2 reads per type). testable: true.
- [QR-008](wiki/quality-requirements/QR-008-safe-evolution-of-derived-projects.md) — Safe evolution of derived projects (flexible, operable; sync loses no project change, such as its language setting). testable: true.
- [QR-009](wiki/quality-requirements/QR-009-translatable.md) — Translatable (flexible; stub, to be detailed from meta#65). testable: false.
- [QR-010](wiki/quality-requirements/QR-010-small-agent-context.md) — Small agent context (efficient, Could; method files < 32,000 tokens for a local 64K model). testable: true.
- [QR-011](wiki/quality-requirements/QR-011-install-and-bootstrap-on-windows-macos-and-linux.md) — Install and bootstrap on Windows, macOS and Linux through all four routes (flexible, operable; Must). testable: true.

## Constraints

- [CON-001](wiki/constraints/CON-001-human-decides-agent-proposes.md) — Human decides, agent proposes (organizational).
- [CON-002](wiki/constraints/CON-002-open-source.md) — Systems42 is open source: MIT for code, CC BY-SA 4.0 for the method, no conditions on a project's own content; consulting/training as business-model context (economic).
- [CON-003](wiki/constraints/CON-003-systems42-is-built-with-systems42.md) — Systems42 is built with Systems42; product is a by-product (organizational).
- [CON-004](wiki/constraints/CON-004-architecture-documented-with-arc42.md) — Architecture is documented with the full arc42 template (technical).
- [CON-005](wiki/constraints/CON-005-ubiquitous-language-is-english.md) — The ubiquitous language of this wiki is English; a per-project choice (organizational; formerly ADR-0005).
- [CON-006](wiki/constraints/CON-006-the-systems42-logo.md) — Systems42 carries the helix logo: colours, canonical files in the archive, rules; wordmark provisional (organizational).

## Resources

- [RES-001](wiki/resources/RES-001-maintainer-funding.md) — Maintainer funding (budget, draft).

## Roadmap

- [RDM-001](wiki/roadmap/RDM-001-first-starter-kit-release.md) — First Starter Kit release, Systems42 `v0.8.0` with metamodel 9 (DR-055): four installation routes and tested dashboard startup, after the release candidate `v0.8.0-rc.1`.
- [RDM-002](wiki/roadmap/RDM-002-starter-kit-update.md) — Starter Kit update: `update` and migration steps, shipped with the first release `v0.8.0`.
- [RDM-003](wiki/roadmap/RDM-003-inbox-and-archive-layout.md) — Inbox and archive layout: metamodel 9 with one migration step; comes before RDM-001.
- [RDM-004](wiki/roadmap/RDM-004-systems42-v0-9-0.md) — Systems42 `v0.9.0` with metamodel 10: actor and scope fields of use cases, the use case diagram, and the unreleased changes since `v0.8.0`.

## Building blocks

- [BB-001](wiki/building-blocks/BB-001-dashboard.md) — Dashboard: a top-level block directly under CTX-001; FR-010 is its driver; its requirements, quality requirements and decisions are in systems42-dashboard. Block code unset. draft.
- [BB-002](wiki/building-blocks/BB-002-metamodel.md) — Metamodel: types, relations, frameworks, stereotypes and page templates; level 1. current.
- [BB-003](wiki/building-blocks/BB-003-metamodel-check.md) — Metamodel check: the automatic consistency check (`metamodel-lint.py`); uses BB-002; level 1. current.
- [BB-004](wiki/building-blocks/BB-004-product-export-and-sync.md) — Product export and sync: current `new-project.sh` workflows. BB-008 is planned to take over `new`.
- [BB-005](wiki/building-blocks/BB-005-workflows.md) — Workflows: loop procedures in `_system/workflows/`, pointed to by thin skills; level 1. outdated, superseded by BB-006.
- [BB-006](wiki/building-blocks/BB-006-loop-skills.md) — Loop skills: one `sys42-<loop>` skill per loop in `.agents/skills/`, long parts as reference files; level 1. current.
- [BB-008](wiki/building-blocks/BB-008-starter-kit-release-builder-and-installer.md) — Starter Kit release builder and installer: planned successor to BB-004 for project creation. Target.

## Solution strategy

## Runtime scenarios

## Deployment nodes

## Crosscutting concepts

## Decisions

Former ADRs keep their number (ADR-NNNN → DR-NNN, see DR-034); gaps are records re-filed as a requirement or a changelog entry.

- [DR-001](wiki/decisions/DR-001-record-architecture-decisions.md) — Record every structural decision as an ADR in `_system/adr/`, using the Nygard format (deprecated; superseded by DR-034).
- [DR-002](wiki/decisions/DR-002-content-type-taxonomy.md) — The typed wiki content types (glossary term, stakeholder, data model, activity model, use case, user story, feature, quality requirement, constraint, issue, plus source), drawing on DDD, arc42, ISO 25010 and ATAM.
- [DR-003](wiki/decisions/DR-003-issues-as-meta-type.md) — Issue as a first-class content type that cross-cuts all others, raised instead of silently resolving contradictions.
- [DR-004](wiki/decisions/DR-004-semantic-anchors.md) — Reusable methodological standards (SMART, PAM, user-story-format, INVEST, MoSCoW) kept as semantic anchors in `_system/anchors/`, cited by alias.
- [DR-006](wiki/decisions/DR-006-provenance-records-location.md) — Slim provenance records live in `raw/sources/`, separate from human-curated originals and from the log's narrative.
- [DR-007](wiki/decisions/DR-007-req42-as-umbrella-anchor.md) — Req42 is the umbrella anchor and methodological reference for the wiki's content types.
- [DR-008](wiki/decisions/DR-008-raw-inbox-ingested-archive.md) — `raw/`'s top level is an inbox for new sources; ingested originals move to `raw/captured/`.
- [DR-009](wiki/decisions/DR-009-context-and-external-interface-types.md) — Introduces the Context (scope) and External interface content types for system boundary and real external systems.
- [DR-011](wiki/decisions/DR-011-method-and-reference-layer.md) — Separates reusable method/reference knowledge from domain knowledge, split between anchors and `docs/`.
- [DR-012](wiki/decisions/DR-012-functional-requirement-stereotypes.md) — Merges feature and user story into one Functional requirement type with stereotype `epic | feature | story`.
- [DR-013](wiki/decisions/DR-013-data-flows-as-edges-context-diagram-as-projection.md) — The context diagram is projected from typed data-flow edges rather than stored directly.
- [DR-014](wiki/decisions/DR-014-context-diagram-actor-roles-and-shapes.md) — The context diagram distinguishes human actors from systems/organizations by shape and collapses duplicate context-level roles.
- [DR-016](wiki/decisions/DR-016-goals-content-type.md) — Introduces the Goal content type for req42 section 01 (vision and objectives).
- [DR-018](wiki/decisions/DR-018-projections-from-typed-edges.md) — Diagrams and cross-cutting matrices are generated as projections of typed edges rather than hand-maintained.
- [DR-019](wiki/decisions/DR-019-data-model-product-and-sum-types.md) — Data-model stereotypes distinguish product types (all fields present) from sum types (one-of variants).
- [DR-021](wiki/decisions/DR-021-file-format-specs-at-boundary-owner.md) — A data flow's file-format spec lives with whichever content type owns that boundary, not as a separate content type.
- [DR-024](wiki/decisions/DR-024-graphical-brand-requirements.md) — Routes graphical/brand requirements to existing content types (Constraint, Functional requirement, Quality requirement, Issue) plus `raw/` for assets, rather than inventing a new type.
- [DR-026](wiki/decisions/DR-026-context-diagram-captured-as-drawn.md) — The workshop context diagram is captured as drawn (one `EIF` per box, `tier:` field), superseding DR-013's "systems only" admission rule for that context; the projection draws one labelled line per neighbour with short labels and a flow table beneath.
- [DR-027](wiki/decisions/DR-027-data-model-projected-from-two-carriers.md) — The data-model class diagram is projected from `relationships:` frontmatter on `DM-` pages, plus glossary terms marked `stereotype: entity|value-object` as `<<term>>` stubs that a `DM-` page supersedes; filtered by bounded context and focusable on one entity.
- [DR-028](wiki/decisions/DR-028-systems42-built-with-itself.md) — Systems42 is built with itself in this repository (dogfooding); product and project content share the repo for now, to be separated later (ISS-006).
- [DR-031](wiki/decisions/DR-031-product-export-via-allow-list-script.md) — Product and project content separated by `_system/scripts/new-project.sh` over an explicit allow-list (`new` / `sync`), driven by the `new-project` skill; resolves ISS-006 with its option 3.
- [DR-034](wiki/decisions/DR-034-decisions-as-madr-records-in-the-wiki.md) — Decisions are MADR records in `wiki/decisions/`; only cross-cutting, hard-to-reverse choices among named alternatives qualify; decisions do not ship to new projects. accepted.
- [DR-035](wiki/decisions/DR-035-explicit-metamodel.md) — The metamodel is explicit: one page per type, relation, framework section and projection in `_system/metamodel/`, enforced by `metamodel-lint.py`; harvested from isaqb-atrium. accepted.
- [DR-036](wiki/decisions/DR-036-arc42-building-blocks-and-drivers.md) — arc42 enters the metamodel with building blocks (A2) and a typed `drivers:` link from decisions and blocks to requirements; harvested from isaqb-atrium. accepted.
- [DR-037](wiki/decisions/DR-037-agents-md-and-agents-skills-as-canonical-locations.md) — Canonical instructions and skills. The Windows amendment replaces Claude Code symlinks with generated files. In review.
- [DR-038](wiki/decisions/DR-038-functional-requirement-notations-and-levels.md) — Model functional requirements through notation-specific levels, with one FR type and use cases as a notation; whole-system scope may name the context; amends DR-012 and DR-035. accepted.
- [DR-039](wiki/decisions/DR-039-one-domain-term-type.md) — Use one Domain Term type for terminology and structured models. Accepted.
- [DR-040](wiki/decisions/DR-040-arc42-sections-4-6-7-8-as-content-types.md) — Model arc42 sections 4, 6, 7 and 8 as one content type each (solution strategy, runtime scenario, deployment node, crosscutting concept). Accepted.
- [DR-041](wiki/decisions/DR-041-no-operations-log.md) — No operations log: commits, source records and resolutions carry the history. Amends DR-006. Accepted.
- [DR-042](wiki/decisions/DR-042-diagrams-in-a-text-syntax-replace-activity-models.md) — Diagrams in a text syntax (PlantUML, Mermaid) replace activity models: one page, one fenced block, `shows:` keeps them current. accepted.
- [DR-043](wiki/decisions/DR-043-q42-dimensions-classify-quality-requirements.md) — Q42 dimensions, one or more, classify quality requirements instead of the ISO 25010 attribute (meta#35). accepted.
- [DR-044](wiki/decisions/DR-044-types-and-stereotypes-hold-the-rules-templates-hold-only-the-page.md) — Types and stereotypes hold the rules, templates hold only the page: notations become FR stereotypes, a stereotype extends one type with its own fields and template (`<!-- super -->`), files are named `<construct>.<name>.md`. Amends DR-035, DR-038. Accepted.
- [DR-045](wiki/decisions/DR-045-the-product-is-multilingual-the-project-language-selects.md) — The product is multilingual; `language:` in `wiki.yaml` selects the project language, templates and labels; the product ships no req42 reading copy. Amends DR-007, DR-011. accepted.
- [DR-046](wiki/decisions/DR-046-roadmap-owns-release-assignments.md) — Roadmap owns release assignments for the story map. Amends DR-018. accepted.
- [DR-047](wiki/decisions/DR-047-systems42-installs-into-a-repository.md) — Systems42 installs into a repository, empty or existing; a standalone wiki is an install into an empty repository. accepted.
- [DR-048](wiki/decisions/DR-048-one-living-spec-per-system-in-a-home-repository.md) — One living spec per system, in a home repository that names the code repositories it covers. accepted.
- [DR-049](wiki/decisions/DR-049-systems42-lives-in-one-visible-sys42-folder-with-method-spec.md) — One visible `sys42/` folder with `method/`, `spec/` and `custom/`; captured sources in `raw/captured/`; amends DR-037, DR-028, DR-008 and DR-031. accepted.
- [DR-050](wiki/decisions/DR-050-build-one-manifest-backed-starter-kit-per-release.md) — One manifest-backed Starter Kit per release, including the tested dashboard pin. Draft.
- [DR-053](wiki/decisions/DR-053-ship-project-changing-metamodel-changes-as-frozen-migration.md) — Project-changing metamodel changes ship as frozen migration steps per metamodel version, run in order by `update`. Draft.
- [DR-054](wiki/decisions/DR-054-the-inbox-holds-pending-sources-the-archive-holds-captured-o.md) — `inbox/` replaces `raw/`; captured originals and source records move to `archive/`; amends DR-006, DR-008, DR-049 and DR-024. Accepted.
- [DR-055](wiki/decisions/DR-055-systems42-uses-semantic-versioning-the-metamodel-counts-revi.md) — Systems42 uses semantic versioning, and the metamodel version is a whole number that counts revisions (0.8, then 9). First stable release `v0.8.0`, 1.0 planned for early January 2027. Accepted.
- [DR-056](wiki/decisions/DR-056-the-method-is-under-cc-by-sa-4-0-a-project-s-own-content-is.md) — The method and our own wikis are under CC BY-SA 4.0, code under MIT; a project's own content carries no conditions. Accepted.

## Issues

- [ISS-001](wiki/issues/ISS-001-open-source-license-not-chosen.md) — Which open-source license does Systems42 use? Resolved 2026-12-02: MIT for code, CC BY-SA 4.0 for method content (LICENSE, meta#85).
- [ISS-002](wiki/issues/ISS-002-goal-baselines-missing.md) — Objectives lack baselines, targets and horizons. Resolved 2026-12-02: three baselines measured from Git, the rest estimated, all with target and horizon.
- [ISS-003](wiki/issues/ISS-003-standard-definition-for-review-ready-spec.md) — Which standard defines "review-ready", "contradiction-free" and "traceable"? open, minor, question; ISO/IEC/IEEE 29148 added as option 5.
- [ISS-004](wiki/issues/ISS-004-term-asset-is-ambiguous.md) — The term "asset" is ambiguous. resolved, minor, ambiguity.
- [ISS-005](wiki/issues/ISS-005-req42-assets-and-teams-excluded-without-rationale.md) — Why are req42 sections 09 Assets and 10 Teams out of scope? resolved, major, gap.
- [ISS-006](wiki/issues/ISS-006-separate-product-from-project-content.md) — How are product files separated from project content? resolved 2026-10-10 by [[DR-031-product-export-via-allow-list-script|DR-031]] (export script over an allow-list), major, risk.
- [ISS-007](wiki/issues/ISS-007-pass-thresholds-for-model-and-harness-independence.md) — How many models and harnesses must pass QR-001/QR-002? Resolved 2026-12-02: a reference set of 3 harnesses, 2 frontier models and 1 local LLM.
- [ISS-008](wiki/issues/ISS-008-clarify-loop-is-referenced-but-undefined.md) — The Clarify loop is referenced by Capture and Inspect but nowhere defined. resolved 2026-10-16 (option 3; GLO-020, ACT-003, FR-028), major, gap.
- [ISS-009](wiki/issues/ISS-009-inspect-vocabulary-collides-with-constraint-type.md) — Inspect's "rules/guardrails/constraints" collides with the Constraint content type. Resolved 2026-12-02: the term is "rule" (DT-028).
- [ISS-017](wiki/issues/ISS-017-id-allocation-across-parallel-branches.md) — How are IDs allocated when pages are created on parallel branches? Resolved 2026-12-02: `TYPE-NNN` stays, `git log --all` gives the next number, lint fails on a duplicate ID.
- [ISS-018](wiki/issues/ISS-018-several-adrs-are-requirements-in-disguise.md) — Several ADRs are requirements or conventions in disguise, and the ADR rule is too soft. resolved 2026-10-17 by DR-034 (FR-009 built), major, gap.
- [ISS-019](wiki/issues/ISS-019-use-cases-folder-redundant.md) — Are Activity Models stored pages or should Activity Diagrams be projections? resolved 2026-12-02: stored diagram pages (DR-042).
- [ISS-020](wiki/issues/ISS-020-metric-definition-versus-glossary-term.md) — How does a metric definition relate to a glossary term of the same name? Resolved 2026-12-02: a metric is a domain term with `stereotype: metric`.
- [ISS-021](wiki/issues/ISS-021-final-wordmark.md) — What is the final systems42 wordmark? open, minor, gap.
- [ISS-022](wiki/issues/ISS-022-rename-the-clarify-loop-to-resolve.md) — Should the Clarify loop be renamed to Resolve? resolved 2026-12-01 (option 1, renamed to Resolve; meta#75).
- [ISS-023](wiki/issues/ISS-023-no-goal-for-maintainers-evolving-the-method.md) — Which goal does evolving the method serve? Resolved 2026-12-02: FR-040 is an enabler (`lane: platform`).
- [ISS-025](wiki/issues/ISS-025-should-recover-s-report-also-wait-for-approval-before-it-ent.md) — Should Recover's report also wait for approval before it enters the inbox? Open; until decided it is an exception.
- [ISS-026](wiki/issues/ISS-026-do-we-need-both-links-between-requirements-and-building-bloc.md) — Do we need both links between requirements and building blocks? Open.

## Sources

- [SRC-001](archive/sources/SRC-001-stakeholder-initial-version.md) — Stakeholder Roles — Initial Version. Origin: `archive/captured/stakeholder - initial version.md`.
- [SRC-002](archive/sources/SRC-002-visions-and-goals.md) — Visions and Goals. Origin: `archive/captured/Visions and Goals.md`.
- [SRC-003](archive/sources/SRC-003-assets-and-team.md) — Assets & Team. Origin: `archive/captured/Assets & Team.md`.
- [SRC-004](archive/sources/SRC-004-additional-requirements.md) — Additional Requirements. Origin: `archive/captured/Additional Requirements.md`.
- [SRC-005](archive/sources/SRC-005-capture-loop-definition.md) — Capture loop definition, dictated 2026-10-06. Origin: `archive/captured/capture - the new name for the former ingest loop.md`.
- [SRC-006](archive/sources/SRC-006-inspect-loop-definition.md) — Inspect loop definition, dictated 2026-10-06. Origin: `archive/captured/inspect - the new name for the former audit loop.md`.
- [SRC-007](archive/sources/SRC-007-team-meeting-2026-10-12.md) — Team meeting decisions, 2026-10-12. Origin: `archive/captured/entscheidungen-meeting-12-10-2026.md`.
- [SRC-008](archive/sources/SRC-008-backlog-structuring-requirements.md) — Backlog structuring requirements. Origin: `archive/captured/backlog-requirements.md`.
- [SRC-009](archive/sources/SRC-009-additional-requirement-types.md) — Additional requirement types. Origin: `archive/captured/requirement-types.md`.
- [SRC-010](archive/sources/SRC-010-clarify-loop-definition.md) — Clarify, the third loop. Origin: `archive/captured/Clarify - the third loop.md`.
- [SRC-011](archive/sources/SRC-011-dashboard-firefox-shutdown.md) — Dashboard shut down in Firefox although the page was open. Origin: `archive/captured/dashboard-firefox-shutdown.md`.
- [SRC-012](archive/sources/SRC-012-functional-requirement-level-and-notation.md) — Functional requirements: separate level and notation. Origin: `archive/captured/functional-requirement-level-and-notation.md`.
- [SRC-013](archive/sources/SRC-013-implement-loop-definition.md) — Implement — the fourth loop (v1). Origin: `archive/captured/Implement - the fourth loop.md`.
- [SRC-014](archive/sources/SRC-014-dashboard-building-block.md) — Dashboard building block. Origin: `archive/captured/dashboard-building-block.md`.
- [SRC-015](archive/sources/SRC-015-dashboard-scope-and-traceability-review.md) — Human-approved Dashboard scope and traceability review. Origin: `archive/captured/dashboard-scope-and-traceability-review.md`.
- [SRC-036](archive/sources/SRC-036-dashboard-requirements-one-home.md) — Dashboard requirements: one home in systems42-dashboard. Origin: `archive/captured/dashboard-requirements-one-home.md`.
- [SRC-037](archive/sources/SRC-037-recover-loop-definition.md) — Recover (archeology): derive requirements and architecture from existing code. Origin: `archive/captured/derive-requirements-from-existing-implementations.md`.
- [SRC-038](archive/sources/SRC-038-arc42-template-v9-en-with-help.md) — arc42 template 9.1, EN, with help; sections 4, 6, 7, 8 only. Origin: `archive/captured/arc42-template-EN-withhelp-markdown/arc42-template-EN.md`.
- [SRC-039](archive/sources/SRC-039-verify-delivery-of-already-built-stories.md) — Verify the delivery of stories that are already built. Origin: `archive/captured/verify-delivery-of-already-built-stories.md`.
- [SRC-040](archive/sources/SRC-040-systems42-logo.md) — The systems42 logo, its files and rules. Origin: `archive/captured/systems42-logo/`.
- [SRC-041](archive/sources/SRC-041-systems42-site-product-users.md) — systems42.org PRODUCT.md, section "Users". Origin: `archive/captured/systems42-site-product-users.md`.
- [SRC-042](archive/sources/SRC-042-requirements-for-types-and-templates.md) — Requirements for the method's types and templates (inspired by meta#77). Origin: `archive/captured/issue-77-types-and-templates.md`.
- [SRC-043](archive/sources/SRC-043-meta-directory-definitions.md) — Meta repository directory definitions (Peter Hruschka, meta#179). Origin: `archive/captured/meta-directories-reworked.md`.
- [SRC-044](archive/sources/SRC-044-resources-teams-in-systems42.md) — Resources & Teams in Systems42. Origin: `archive/captured/resources-and-teams.md`.
- [SRC-045](archive/sources/SRC-045-requirements-documentation-req42.md) — Requirements documentation (req42). Origin: `archive/captured/req42-requirements-documentation.md`.
- [SRC-046](archive/sources/SRC-046-project-conventions-and-meta-retrospectives.md) — Project conventions and Meta retrospectives. Origin: `archive/captured/meta-skill-retrospectives.md`.
- [SRC-047](archive/sources/SRC-047-record-roadmap-entries.md) — Record roadmap entries. Origin: `archive/captured/record-roadmap-entries.md`.
- [SRC-048](archive/sources/SRC-048-a-loop-s-procedure-belongs-in-its-skill.md) — A loop's procedure belongs in its skill (meta#191). Origin: `archive/captured/workflows-into-skills.md`.
- [SRC-049](archive/sources/SRC-049-how-systems42-is-delivered-installed-into-a-repository.md) — How Systems42 is delivered: installed into a repository. Origin: `archive/captured/delivery-install-into-repository.md`.
- [SRC-051](archive/sources/SRC-051-check-skill-names-and-descriptions-against-the-agent-skills.md) — Check skill names and descriptions against the Agent Skills spec (meta#202). Origin: `archive/captured/check-skill-names-and-descriptions.md`.
- [SRC-052](archive/sources/SRC-052-chained-runs-and-sources-from-outside-the-inbox.md) — Chained runs and sources from outside the inbox. Origin: `archive/captured/chained-runs-and-sources-from-outside-the-inbox.md`.
- [SRC-053](archive/sources/SRC-053-start-implement-from-a-roadmap-entry-or-building-block.md) — Start Implement from a roadmap entry or building block. Origin: `archive/captured/start-implement-from-roadmap-or-building-block.md`.
- [SRC-054](archive/sources/SRC-054-recovery-report-capture-at-1315203.md) — Recovery report for Capture at 1315203. Origin: `archive/captured/recovery-systems42-1315203.md`.
- [SRC-055](archive/sources/SRC-055-starter-kit-releases-installation-and-platform-support.md) — Starter Kit releases, installation, and platform support. Origin: `archive/captured/delivery-releases-with-a-manifest.md`.
- [SRC-056](archive/sources/SRC-056-frozen-migration-steps-per-metamodel-version.md) — Frozen migration steps per metamodel version. Origin: `archive/captured/migrations-per-version.md`.
- [SRC-057](archive/sources/SRC-057-cohesion-issue-with-two-directories-captured-and-sources.md) — Cohesion issue with two directories (captured and sources), GitHub issue #213 with comments. Origin: `archive/captured/cohesion-issue-with-two-directories-captured-and-sources.md`.
- [SRC-058](archive/sources/SRC-058-the-starter-kit-version-follows-the-metamodel-version.md) — The Starter Kit version follows the metamodel version, a note from a discussion before the first stable release. Origin: `archive/captured/starter-kit-version-follows-the-metamodel.md`.
- [SRC-059](archive/sources/SRC-059-license-what-applies-to-a-project-that-installs-the-starter.md) — License: what applies to a project that installs the Starter Kit, GitHub issue #226 with comments. Origin: `archive/captured/license-what-applies-to-a-project-that-installs-the-starter-kit.md`.
- [SRC-060](archive/sources/SRC-060-delivery-py-marks-a-requirement-outdated-when-only-a-link-s.md) — delivery.py marks a requirement outdated when only a link's folder changed, GitHub issue #241. Origin: `archive/captured/delivery-check-ignores-a-moved-folder.md`.
- [SRC-061](archive/sources/SRC-061-use-case-diagram-as-a-projection.md) — Use case diagram as a projection, GitHub issue systems42-dashboard#228 with a proposal. Origin: `archive/captured/use-case-diagram-projection.md`.
