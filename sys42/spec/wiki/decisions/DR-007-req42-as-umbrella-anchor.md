---
id: DR-007
type: decision-record
title: "req42 as umbrella anchor and methodological reference"
status: accepted
created: 2026-05-24
updated: 2026-12-23
sources: []
related: []
tags: [decision-record]
aliases: [ADR-0007]
kind: architecture
decided: 2026-05-24
decision-makers: []
consulted: []
informed: []
amends: []
superseded-by: []
---

# req42 as umbrella anchor and methodological reference

> follows [[MADR]] · migrated from `_system/adr/0007-req42-as-umbrella-anchor.md` (ADR-0007) on 2026-10-17

**Status note (as an ADR):** amended 2026-12-23 (the framework pages of the metamodel hold the mapping from section to content type, not the anchor; where Systems42 differs from req42, Systems42 applies)

## Context and Problem Statement
The content types of this wiki (glossary, stakeholders, use cases, user
stories, features, quality requirements, constraints, issues …) are in effect
the sections of the **req42 framework** (Hruschka & Meuten); the
smaller anchors ([[SMART]], [[PAM]], [[INVEST]], [[MoSCoW]],
[[user-story-format]]) are standards that req42 applies *within* those
sections. Until now this methodological origin was recorded nowhere.
[[DR-004-semantic-anchors|DR-004]] established that adding an anchor is a deliberate, ADR-worthy act.

## Considered Options

Not recorded at the time.

## Decision Outcome
req42 is added as an **umbrella anchor** `_system/anchors/req42.md` (citable as
`[[req42]]`), kept slim, and given a **mapping table** from req42 section to
content type/anchor. A more detailed, human-readable reference lives as a
**mirror** under `docs/req42/`. req42 is *method, not domain* — it is **not**
read by the ingest workflow and produces no `wiki/` pages.

Source and license: req42 is published under **CC BY-SA 4.0** (Hruschka &
Meuten). Both files name the authors, license, and canonical source; the
mirror is an adapted summary (not a verbatim copy) and is itself published
under CC BY-SA 4.0.

### Consequences
The methodological foundation of the taxonomy is now explicit, citable, and
checkable (a coverage checklist lives in the anchor). This also makes a
**gap** visible: req42 section 03 *Scope & boundaries* has no content type yet
(relevant once `raw/context-diagram.md` is ingested) — to be decided
separately. Cost: whenever req42 has a major update, both the anchor and the
mirror must be brought up to date (drift against upstream); license
obligations (attribution, share-alike) must be honoured.
