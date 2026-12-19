---
id: SRC-042
type: source
title: Requirements for the method's types and templates
status: captured
created: 2026-12-01
updated: 2026-12-01
tags: [source]
source-type: document
origin: archive/captured/issue-77-types-and-templates.md
captured: 2026-12-01
sha256: 66665bf9122f3a369b8dde8f72c92d30de9e3a7f632c7616270d288bdcfb21b7
captured-pages:
  - "[[DT-027-metamodel]]"
  - "[[FR-040-evolve-the-method]]"
  - "[[FR-041-check-the-metamodel-for-consistency]]"
  - "[[FR-042-carry-method-changes-into-derived-projects]]"
  - "[[FR-017-define-consistency-rules-as-checkable-guardrails]]"
  - "[[QR-006-every-fact-in-one-place]]"
  - "[[QR-007-understandable-for-maintainers]]"
  - "[[QR-008-safe-evolution-of-derived-projects]]"
  - "[[QR-009-translatable]]"
  - "[[QR-010-small-agent-context]]"
  - "[[QR-001-model-independence]]"
  - "[[BB-002-metamodel]]"
  - "[[BB-003-metamodel-check]]"
  - "[[BB-004-product-export-and-sync]]"
  - "[[STK-008-founders-and-maintainers]]"
  - "[[ISS-023-no-goal-for-maintainers-evolving-the-method]]"
---

# Requirements for the method's types and templates

Six requirements for the method's types and templates, inspired by [meta#77](https://github.com/systems42-org/systems42/issues/77) and selected by Peter Gerstbach, together with the parts of the product they concern.

## Closing round
1. FR-040 has no goal and no success metric. Link GOAL-003 or leave it? → A goal for the maintainers is missing; left open for now, see [[ISS-023-no-goal-for-maintainers-evolving-the-method]].
2. Run a verify run for FR-041 and FR-042, whose tools already exist? → Not now; #77 rebuilds both, and Implement records their delivery.
3. Is FR-040 a feature or an epic? → An epic.
4. QR-008 names the language setting as a requirement. → Only as an example of a project's own change.

## Decisions while grilling
1. Item 6 (small agent context) becomes its own quality requirement, QR-010. QR-001 only links it: smaller models are the reason for the budget.
2. QR-010's measure uses a reference model of the class Gemma 4 26B (e.g. `gemma4:26b-nvfp4` via Ollama), run locally with a practical 64K window. The method files a run loads stay under 32,000 tokens and do not grow with languages, types or notations the run does not touch. The index is wiki content and stays outside the budget, noted as a tension. Priority Could, because today only frontier models are used.
3. Item 4 (stereotypes are checked) splits in two. Checking the metamodel is a maintainer story (FR-041). Checking a page against its stereotype is an example criterion in FR-017, for Inspect.
4. Requirements stay general. Each gets one or two acceptance criteria with a single "such as" example, and no design (field names, file paths, messages).
5. "Lint" is a solution term. Requirements say "the automatic consistency check of the metamodel"; the tool name appears only on BB-003.
6. No feature or story covered maintainers evolving the method. A new feature FR-040 "Evolve the method" holds FR-041 (consistency check) and FR-042 (carry method changes into derived projects). All three are Must.
7. A domain term "Metamodel" (DT-027) is created.
8. Items 1, 2, 3 and 5 become QR-006 to QR-009, all Must. QR-009 is a stub, to be detailed from [meta#65](https://github.com/systems42-org/systems42/issues/65); it asks that the method's text is easy to translate, not how files are copied.
9. Three level-1 building blocks are created for the parts of the product the source names: BB-002 Metamodel, BB-003 Metamodel check, BB-004 Product export and sync.
10. "Sync" is a solution term as well (human, 2026-12-04, rework [meta#158](https://github.com/systems42-org/systems42/issues/158)). [[FR-042-carry-method-changes-into-derived-projects|FR-042]] says that a method change is carried into the project; the mechanism is named on BB-004.
