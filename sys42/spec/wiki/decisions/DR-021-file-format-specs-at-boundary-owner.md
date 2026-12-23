---
id: DR-021
type: decision-record
title: "File-format specifications live at the boundary owner of the data flow"
status: accepted
created: 2026-06-01
updated: 2026-10-17
sources: []
related: []
tags: [decision-record]
aliases: [ADR-0021]
kind: architecture
decided: 2026-06-01
decision-makers: []
consulted: []
informed: []
amends: []
superseded-by: []
---

# File-format specifications live at the boundary owner of the data flow

> follows [[MADR]] · migrated from `_system/adr/0021-file-format-specs-at-boundary-owner.md` (ADR-0021) on 2026-10-17

## Context and Problem Statement
ADR-0020 established that configuration entities
(Entity A, Entity B,
Entity C/locations, Entity D catalog) are
loaded from files, and that the file formats are specified *outside* the data models — the
data model keeps only requirement-level facts. That left an open question: **where exactly**
does a file-format specification (column layout, delimiter, encoding, decimal separator,
versioning) live in the wiki?

Three candidates were on the table:

- **A new content type** "File format" — rejected: a format spec is not an independent
  requirement unit, it is an attribute of a *data flow*. A new type would fragment the schema
  and duplicate provenance.
- **On the data model** (DM-001/003/004/006) — rejected: a data model describes entities,
  attributes and relationships, not the wire format of one particular inbound channel. The
  same entity can arrive through several channels.
- **At the boundary where the data crosses the system edge** (path A) — chosen.

The format proposals already drafted in `raw/drafts/` (`entity-d-format-proposal.md`,
`entity-c-format-proposal.md`, `entity-a-format-proposal.md`,
`entity-b-format-proposal.md`) all describe *imports* — i.e. flows that cross the system
boundary. That is the natural home.

## Considered Options

A new content type "File format", the data model, or the boundary owner of the data flow, compared in the Context and Problem Statement above. The boundary owner was chosen.

## Decision Outcome
1. **A file-format specification lives at the boundary owner of its data flow** — the wiki
   node that owns the edge across which the data enters or leaves the system. No new content
   type is introduced.
2. **External feeds** — recurring data crossing an edge to/from an external *system* — carry
   their format on the External Interface node, inside the
   relevant `flows:` entry. The Entity D catalog import (System X, yearly) is specified on
   that system's external interface.
3. **Internal configuration imports** — bootstrapping files loaded at program start, with no
   external partner system — are specified on the system-administration
   bootstrapping requirement (the boundary owner is the admin/deployment action, not an EIF).
   The three CSV formats for Entity C, Entity A, and Entity B live there.
4. **Data models only reference.** DM-001/003/004/006 link to the boundary node that owns the
   format; they never restate column layouts or delimiters.
5. **Every format spec carries a fictive example** *(added 2026-06-04)* — a fenced
   ` ```csv ` block of 5–8 rows inside the spec section on the boundary-owner page,
   exercising the edge cases the validation rules name (encoding of non-ASCII characters,
   optional columns such as Entity C's `phone`/`email` "and/or"). The example is part of the
   spec: no separate example files, no asset folder, no new rubric — a "supporting
   models" home was considered and rejected (it would re-scatter what this ADR
   consolidated; an example is spec content, not a model). Development copies the block
   as a test fixture.

### Consequences
- The format-spec question is answered without growing the content-type taxonomy
  ([[DR-002-content-type-taxonomy|DR-002]] stays intact).
- There is exactly one home per format, co-located with the trigger/direction/partner facts
  it belongs to — provenance and the format spec sit together.
- A given entity reachable through multiple channels can carry one format per channel, each on
  its own boundary node, without contradiction.
- Follow-up work (separate to-dos): create the FR-006 config-import story/stories and anchor
  the Entity C format there; bring `entity-a-format-proposal.md` and
  `entity-b-format-proposal.md` onto CSV, grill, and ingest them likewise; DM-001/003/006
  become reference-only.
- Reversal would mean relocating every format block and reintroducing a rejected content type —
  hence this record.
