---
id: CTX-001
type: context
title: Systems42 scope
status: draft
created: 2026-10-07
updated: 2026-12-18
sources: ["[[SRC-004-additional-requirements]]", "[[SRC-041-systems42-site-product-users]]", "[[SRC-055-starter-kit-releases-installation-and-platform-support]]"]
related: ["[[DT-002-starter-kit]]", "[[CON-002-open-source]]", "[[CON-003-systems42-is-built-with-systems42]]", "[[STK-001-business-analysts]]", "[[STK-002-requirements-engineers]]", "[[STK-003-product-owners]]", "[[STK-004-software-system-architects]]", "[[STK-005-development-teams]]", "[[STK-006-it-management]]", "[[STK-007-subject-matter-experts]]", "[[STK-010-people-new-to-code]]", "[[STK-011-power-users]]"]
tags: [context]
kind: business
diagram: generated
---

# Systems42 scope

**Diagram.** _Projected_ — generated from the external interfaces (`EIF.flows`) and the
user roles' `provides:`/`receives:` edges ([[DR-013-data-flows-as-edges-context-diagram-as-projection|DR-013]]); not hand-maintained here.

**In scope.** Systems42 delivers, as open source ([[CON-002-open-source|CON-002]]):
- the [[DT-002-starter-kit|Starter Kit]] — a ZIP (Karpathy-pattern wiki +
  compatible dashboard release) and its installation tools on GitHub Releases, see [[FR-050-install-systems42-into-a-repository]];
- the **Systems42 Users Guide** (modelled on bmad-method.org) — the main means to
  [[GOAL-005-fast-adoption|GOAL-005]];
- **worked examples** (modelled on examples.arc42.org).

**Out of scope.**
- **Training and consulting offerings** (e.g. one-day PO jump-start, Dev-Team
  jump-start). They are the maintainers' business, which Systems42 is meant to
  trigger — context on [[CON-002-open-source|CON-002]], not part of the product.

**External interfaces.** None captured yet.

**User roles.**
- [[STK-001-business-analysts|Business Analysts]], [[STK-002-requirements-engineers|Requirements Engineers]],
  [[STK-003-product-owners|Product Owners]], [[STK-004-software-system-architects|Architects]] — capture
  sources and maintain the specification.
- [[STK-005-development-teams|Development Teams]] — implement from the spec.
- [[STK-006-it-management|IT Management]] — decides on adoption, receives reports.
- [[STK-007-subject-matter-experts|Subject Matter Experts]] — contribute sources, review the specification.
- [[STK-011-power-users|Power users]] — contribute sources, adopt the method.
- [[STK-010-people-new-to-code|People new to code]] — describe a system or a domain, adopt the method.

**Explanation.** Systems42 is a method plus tooling; the product boundary is
what ships openly (kit, guide, examples). Commercial services sit outside it.

**Related approaches.** **BMAD** and **OpenSpec** are similar tools and
competitors — not systems Systems42 must be compatible with (see
[[QR-002-harness-independence|QR-002]]). BMAD also serves as a role model: the
Users Guide is modelled on bmad-method.org, the services offering on bmad.com.
Kept out of the vision on purpose (human decision, 2026-10-07): no market
positioning clause until a real comparison exists.

> [!note] Open points
> - External neighbours (LLM providers, agentic harnesses, the release host) are
>   not yet modelled as `[[EIF-...]]` pages.
