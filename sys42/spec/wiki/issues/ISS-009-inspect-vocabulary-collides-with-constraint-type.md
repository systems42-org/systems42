---
id: ISS-009
type: issue
title: Inspect's "rules/guardrails/constraints" collides with the Constraint content type
status: resolved
created: 2026-10-06
updated: 2026-12-02
sources: ["[[SRC-006-inspect-loop-definition]]"]
related: ["[[DT-004-inspect]]", "[[ACT-002-inspect]]", "[[DT-028-rule]]"]
tags: [issue]
severity: minor
kind: ambiguity
raised-by: agent
resolved: 2026-12-02
---

# Inspect's "rules/guardrails/constraints" collides with the Constraint content type

**What's unresolved.** The Inspect source says the spec is checked against "predefined rules/guardrails/constraints" — three words for one thing, and one of them, *constraint*, is already a Systems42 content type with a different meaning (a technical, organizational or legal limit on the *solution space*, `wiki/constraints/`). The ubiquitous language needs one word for "the rules a spec is checked against", and it should not be *constraint*.

**Affects.** [[DT-004-inspect]] (the definition currently says "rules (guardrails)"), [[ACT-002-inspect]] (step 1), the Constraint content type in `CLAUDE.md`, and the wiki's own instance `_system/workflows/inspect.md`, whose checks are those rules.

**Context / evidence.** [[SRC-006-inspect-loop-definition]]: "The content of the spec is checked against predefined rules/guardrails/constraints". `CLAUDE.md`, content types: "Constraint — Technical/organizational/legal limit on the solution space." The not-yet-captured Clarify source (inbox) also says humans may provide "new rules/guardrails".

**Options.**
1. Canonical term **guardrail** — a predefined rule the spec is checked against; *constraint* stays the content type. Glossary entry `GLO-` for guardrail; Inspect pages already lean this way.
2. Canonical term **inspection rule** — plainer, but the Clarify source already uses "guardrails".
3. Keep all three words as synonyms — rejected by the one-meaning-per-term rule unless the human insists.

**Resolution.** Decided by the human on 2026-12-02: the one term is
**rule** ([[DT-028-rule|DT-028]]), a check Inspect runs against the spec,
declared in the metamodel (`_system/metamodel/rules/`, `construct: rule`).
"Guardrail" and "constraint" are not used in this sense. *Constraint* stays
the content type.
