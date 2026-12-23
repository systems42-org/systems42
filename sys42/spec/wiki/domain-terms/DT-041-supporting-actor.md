---
id: DT-041
type: domain-term
title: Supporting actor
status: draft
created: 2026-12-23
updated: 2026-12-23
sources: ["[[SRC-061-use-case-diagram-as-a-projection]]"]
related: ["[[DT-040-primary-actor]]", "[[DT-010-scope-building-block]]", "[[FR-068-name-the-actors-and-the-scope-of-a-use-case-in-fields]]"]
tags: [domain-term]
aliases: [secondary actor]
translations: {}
bounded-context: Systems42 method
agreed: false
stereotype:
---

# Supporting actor

**Definition.** A stakeholder, external interface or building block outside the [[DT-010-scope-building-block|use-case scope]] that provides a service to it in a use case.

**In context.** A use case lists its supporting actors in `supporting-actors:` ([[FR-068-name-the-actors-and-the-scope-of-a-use-case-in-fields|FR-068]]). For example, a payment provider supports the use case "Check out as guest".

**Distinguish from.** [[DT-040-primary-actor|Primary actor]]: the one whose goal the use case is.
