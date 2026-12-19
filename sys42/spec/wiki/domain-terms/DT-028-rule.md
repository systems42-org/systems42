---
id: DT-028
type: domain-term
title: Rule
status: draft
created: 2026-12-02
updated: 2026-12-11
sources: ["[[SRC-006-inspect-loop-definition]]"]
related: ["[[DT-004-inspect]]", "[[DT-027-metamodel]]", "[[ISS-009-inspect-vocabulary-collides-with-constraint-type]]"]
tags: [domain-term]
aliases: [rule, metamodel rule]
bounded-context: Systems42 method
agreed: false
stereotype:
---

# Rule

**Definition.** A predefined check that [[DT-004-inspect|Inspect]] runs against the content of the spec, declared as one page in the [[DT-027-metamodel|metamodel]] (`sys42/method/metamodel/rules/`, `construct: rule`) with what it checks, how confident the check is and what a finding becomes.

**In context.** Inspect checks every page a rule applies to and turns each finding into an Issue for a human to resolve, for example `rule-fr-traces-to-goal` (an epic or feature names the goal it serves).

**Distinguish from.**
- *Constraint*: the content type in C3, a limit on the solution space. A rule checks the spec, a constraint limits the system.
- *Guardrail*: the Inspect source's word for the same thing. The wiki uses only "rule".
