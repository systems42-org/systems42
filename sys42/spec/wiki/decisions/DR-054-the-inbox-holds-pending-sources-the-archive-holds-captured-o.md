---
id: DR-054
type: decision-record
title: The inbox holds pending sources, the archive holds captured originals and source records
status: accepted
created: 2026-12-19
updated: 2026-12-20
sources: ["[[SRC-057-cohesion-issue-with-two-directories-captured-and-sources]]"]
related: ["[[DT-038-inbox]]", "[[DT-039-archive]]", "[[RDM-003-inbox-and-archive-layout]]", "[[DR-053-ship-project-changing-metamodel-changes-as-frozen-migration]]"]
tags: [decision-record]
aliases: []
kind: architecture
decided: 2026-12-18
decision-makers: [Gernot Starke, Peter Gerstbach]
consulted: []
informed: []
drivers: ["[[GOAL-005-fast-adoption]]"]
amends: ["[[DR-006-provenance-records-location]]", "[[DR-008-raw-inbox-ingested-archive]]", "[[DR-049-systems42-lives-in-one-visible-sys42-folder-with-method-spec]]", "[[DR-024-graphical-brand-requirements]]"]
superseded-by: []
---

# The inbox holds pending sources, the archive holds captured originals and source records

> follows [[MADR]]

## Context and Problem Statement

`sys42/spec/raw/` is the inbox for sources that await Capture ([[DR-008-raw-inbox-ingested-archive|DR-008]]). It also holds two folders that are not inbox: `captured/`, the unchanged originals of captured sources, and `sources/`, the source records ([[DR-006-provenance-records-location|DR-006]]). Both keep what Capture has processed. The name `raw` comes from the Karpathy pattern and does not tell a newcomer what the folder is for. Where do the two folders go, and what is the inbox called?

## Decision Drivers

- A folder holds one kind of thing: what waits, or what is kept.
- People new to Systems42 read the layout from the folder names ([[GOAL-005-fast-adoption|GOAL-005]]).
- The human owns the inbox. The agent writes the source records and moves the originals, so both belong outside it.

## Considered Options

1. Keep `raw/` with `captured/` and `sources/` inside.
2. `sys42/spec/wiki/archive/`.
3. `sys42/spec/archive/` beside `raw/`.
4. `sys42/spec/archive/` beside `sys42/spec/inbox/`, which replaces `raw/`.

## Decision Outcome

Chosen option: **4**, because every folder in `spec/` then has one role and a name that says it.

```text
sys42/spec/
├── index.md
├── inbox/          sources that await Capture
├── archive/
│   ├── captured/   the originals of captured sources, unchanged
│   └── sources/    one source record (SRC-NNN) per captured source
└── wiki/
```

- The [[DT-038-inbox|inbox]] replaces `raw/`. Everything in it awaits Capture.
- The [[DT-039-archive|archive]] holds `captured/` and `sources/` under the names they have. `sources/` keeps the name of the Source type and its `SRC` prefix.
- `raw/assets/` goes. A binary asset is captured like any other source, and its original sits in `archive/captured/`. A project with files in `raw/assets/` moves them to `archive/assets/`.
- A link to a source record names the file alone, `[[SRC-005-capture-loop-definition]]`, never its path.
- The metamodel version goes to 9, a whole number since [[DR-055-systems42-uses-semantic-versioning-the-metamodel-counts-revi|DR-055]]: the Source type changes its folder, and the dashboard has to react.
- An existing project moves with one migration step from 0.8 to 9 ([[RDM-003-inbox-and-archive-layout|RDM-003]]). It is a frozen step as [[DR-053-ship-project-changing-metamodel-changes-as-frozen-migration|DR-053]] defines it.
- The capture skill recognises "raw" as a name for the inbox until the second Starter Kit release ([[SRC-057-cohesion-issue-with-two-directories-captured-and-sources#Decisions in the opening round|opening-round decision]]).
- Earlier decision records name the old layout and stay as written: `raw/` is now `inbox/`, `raw/captured/` is `archive/captured/`, `raw/sources/` is `archive/sources/`.

### Consequences

- Good: the rule that the human owns the inbox and the agent writes nothing there unapproved holds without exception. Before, the agent wrote its source records into `raw/sources/`.
- Good: files only move. Every sha256 stays valid, and the folder depth stays the same, so relative links inside archived originals still resolve.
- Bad: every project migrates once. Dashboard 0.27.2 requires `sys42/spec/raw/` and does not start on a migrated wiki, so a dashboard release that reads both layouts comes first.
- Bad: links to `sys42/spec/raw/` in GitHub issues and comments break.
- Bad: `archive/sources/` holds the records, and the sources themselves sit in `archive/captured/`. DR-008 accepted this for clear ownership, and it stays.
- Amends [[DR-006-provenance-records-location|DR-006]]: source records live in `archive/sources/`.
- Amends [[DR-008-raw-inbox-ingested-archive|DR-008]]: the inbox is a folder of its own, and captured originals move to `archive/captured/`.
- Amends [[DR-049-systems42-lives-in-one-visible-sys42-folder-with-method-spec|DR-049]]: `spec/` holds `inbox/`, `archive/` and `wiki/`.
- Amends [[DR-024-graphical-brand-requirements|DR-024]]: assets have no folder of their own. [[ISS-004-term-asset-is-ambiguous|ISS-004]] had kept the name `raw/assets/`.

## Pros and Cons of the Options

- **1.** No migration. The inbox keeps holding what is not inbox.
- **2.** `wiki/` holds one folder per content type, and the metamodel check rejects any other folder there.
- **3.** Separates inbox and archive. The name `raw` still needs explaining.
- **4.** One more rename in the same migration.
