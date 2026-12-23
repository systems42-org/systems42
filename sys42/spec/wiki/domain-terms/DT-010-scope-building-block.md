---
id: DT-010
type: domain-term
title: Use-case scope
status: draft
created: 2026-10-13
updated: 2026-12-23
sources:
- '[[SRC-008-backlog-structuring-requirements]]'
- '[[SRC-014-dashboard-building-block]]'
- '[[SRC-015-dashboard-scope-and-traceability-review]]'
- '[[SRC-061-use-case-diagram-as-a-projection]]'
related:
- '[[DT-006-building-block]]'
- '[[DT-007-building-block-level]]'
- '[[DT-009-goal-level]]'
- '[[FR-005-link-a-requirement-to-a-building-block]]'
- '[[FR-068-name-the-actors-and-the-scope-of-a-use-case-in-fields]]'
- '[[BB-001-dashboard]]'
tags:
- domain-term
aliases:
- system under discussion
- SuD
- scope building block
- GLO-010
- GLO-010-scope-building-block
bounded-context: Systems42 method
agreed: false
stereotype: null
---

# Use-case scope

**Definition.** The one system boundary ("system under discussion") of a use case: either a [[DT-006-building-block|building block]] or the whole-system context. Every use case has exactly one scope, stored as one `use-case-scope:` link.

**In context.** Further building blocks that take part in or realize the use case are attached as additional links, not as scope ([[FR-005-link-a-requirement-to-a-building-block|FR-005]]). For example, a use case for rendering the requirement hierarchy can name [[BB-001-dashboard|Dashboard]] as its scope. The Dashboard sits directly within [[CTX-001-systems42-scope|Systems42]]; the parent tree does not determine the use case's goal level.

A whole-system use case, such as Capture or Inspect, may name [[CTX-001-systems42-scope]] directly as its scope; no additional whole-system building-block page is required.

**Distinguish from.** [[DT-009-goal-level|Goal level]] — how high the goal sits, independent of scope. The [[CTX-001-systems42-scope|context (scope)]] page — the boundary of the whole system, req42 section 03; it is not a node in the building-block tree.
