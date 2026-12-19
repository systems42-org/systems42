---
id: DR-008
type: decision-record
title: "raw/ as inbox, ingested originals move to raw/ingested/"
status: accepted
created: 2026-05-24
updated: 2026-12-19
sources: []
related: []
tags: [decision-record]
aliases: [ADR-0008]
kind: architecture
decided: 2026-05-24
decision-makers: []
consulted: []
informed: []
amends: []
superseded-by: []
---

# `raw/` as inbox, ingested originals move to `raw/ingested/`

> follows [[MADR]] · migrated from `_system/adr/0008-raw-inbox-ingested-archive.md` (ADR-0008) on 2026-10-17

> Amended by [[DR-054-the-inbox-holds-pending-sources-the-archive-holds-captured-o|DR-054]]
> (2026-12-19): the inbox is a folder of its
> own, `sys42/spec/inbox/`, and captured originals move to `sys42/spec/archive/captured/`.

## Context and Problem Statement
After [[DR-006-provenance-records-location|DR-006]], human source files sat flat in `raw/`, mixed with sources
already processed and sources not yet processed. As the number of sources
grows, this makes it hard to see *what still needs to be ingested*. The
original files themselves must not be deleted (drift detection via sha256,
re-derivation, provenance), but they do not need to permanently occupy the
"inbox".

## Considered Options

Not recorded at the time.

## Decision Outcome
The **top level of `raw/` is the inbox**: only *new, not-yet-ingested*
sources. Once a source is ingested, its original is moved to
**`raw/ingested/`**, and the corresponding `SRC-NNN` `origin:` is updated to
the new path.

That gives `raw/` the following shape:
- **top level** — inbox (new, unprocessed sources)
- **`raw/ingested/`** — archived originals after ingest (human, immutable)
- **`raw/sources/`** — agent-generated provenance records `SRC-NNN` ([[DR-006-provenance-records-location|DR-006]])

The ingest workflow gets a closing step for this (step 8); the audit workflow
checks sha256 drift against the file at the `origin:` path.

### Consequences
The inbox shows outstanding ingest work at a glance; processed originals
remain preserved and checkable. Because files are only moved (not modified),
all sha256 baselines stay valid. Cost: one extra move step per ingest and
upkeep of the `origin:` path. Trade-off of the chosen **flat** layout:
`sources/` (records) and `ingested/` (files) are similarly named siblings —
accepted deliberately, to keep human originals out of the agent-owned
`raw/sources/` (clear ownership).

## Amendment (2026-12-11, `raw/captured/`)

[[DR-049-systems42-lives-in-one-visible-sys42-folder-with-method-spec|DR-049]] moves the inbox into `sys42/spec/raw/` and renames the archive after the
loop: a captured source's original moves to **`sys42/spec/raw/captured/`**
instead of `raw/ingested/`, and its record says `status: captured` and
`captured-pages:`. The shape stays the same: the top level is the inbox, the
archive holds the unchanged originals, so every sha256 baseline stays valid.
