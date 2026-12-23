---
id: DT-040
type: domain-term
title: Primary actor
status: draft
created: 2026-12-23
updated: 2026-12-23
sources: ["[[SRC-061-use-case-diagram-as-a-projection]]"]
related: ["[[DT-041-supporting-actor]]", "[[DT-010-scope-building-block]]", "[[FR-068-name-the-actors-and-the-scope-of-a-use-case-in-fields]]"]
tags: [domain-term]
aliases: []
translations: {}
bounded-context: Systems42 method
agreed: false
stereotype:
---

# Primary actor

**Definition.** The one stakeholder, external interface or building block whose goal a use case is.

**In context.** Every use case names exactly one primary actor in `primary-actor:` ([[FR-068-name-the-actors-and-the-scope-of-a-use-case-in-fields|FR-068]]). It stands outside the [[DT-010-scope-building-block|use-case scope]].

**Distinguish from.** [[DT-041-supporting-actor|Supporting actor]]: helps the scope to reach the goal, which is not its own.
