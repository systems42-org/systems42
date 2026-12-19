---
title: Definition of lifecycle
author: Gernot Starke
date: 2026-11-30
origin: Claude Code discussion on simplifying the metamodel
---

# Definition of lifecycle

Source: Gernot Starke found the explanation of the type key `lifecycle` in
`_system/metamodel/meta-metamodel.md` ("which status list applies: `content`,
`issue`, `source`") hard to understand. This note proposes a definition. It
belongs with [[type-stereotype-and-plain-term]], whose definition of type
names the lifecycle.

## Proposal: define lifecycle

**Lifecycle.** The set of values a page's `status` field may take, in the
order a page usually moves through them. Every type names exactly one
lifecycle, and all pages of that type share it, whatever their stereotype.

The metamodel defines three lifecycles:

| Lifecycle | Allowed `status` values | Used by |
|---|---|---|
| `content` | draft → review → accepted → deprecated | 15 of the 17 types: requirements, domain terms, goals, stakeholders, architecture pages, decision records |
| `issue` | open → in-progress → resolved → wontfix | Issue only |
| `source` | ingested | Source only |

So `lifecycle: content` on a type page means "pages of this type move from
draft to accepted". `lifecycle: issue` means "pages of this type are open
until resolved or wontfix". An Issue is never accepted, and a requirement is
never resolved.

## Why it sits on the type

The lifecycle is fixed per type and never varies by stereotype: a vision and
an objective both go from draft to accepted. A sub-kind that needed its own
status values would have to be a type of its own.

## Open point: the name of the key

"Lifecycle" is a large word for "which status values are allowed". Options:

1. Keep `lifecycle` and use the definition above in the meta-metamodel.
2. Rename the key to `status-values`, which says what it holds. This touches
   every type page, the meta-metamodel and `metamodel-lint.py`, and any
   dashboard code that reads the key.
