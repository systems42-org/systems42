---
id: DT-039
type: domain-term
title: Archive
status: draft
created: 2026-12-19
updated: 2026-12-19
sources: ["[[SRC-057-cohesion-issue-with-two-directories-captured-and-sources]]"]
related: ["[[DT-038-inbox]]", "[[DT-003-capture]]", "[[DT-029-specification-wiki]]", "[[DR-054-the-inbox-holds-pending-sources-the-archive-holds-captured-o]]"]
tags: [domain-term]
aliases: []
translations: {}
bounded-context: Systems42
agreed: false
stereotype:
---

# Archive

**Definition.** The folder of a [[DT-029-specification-wiki|specification wiki]] that keeps what [[DT-003-capture|Capture]] has processed: the unchanged original of every captured source and one source record for each.

**In context.** The archive is `sys42/spec/archive/` ([[DR-054-the-inbox-holds-pending-sources-the-archive-holds-captured-o|DR-054]]) and has two folders:

- `captured/` holds the originals. Nobody edits them: the source record holds each original's sha256, and [[DT-004-inspect|Inspect]] checks the file against it.
- `sources/` holds the source records (`SRC-NNN`), which the agent writes: where the source came from, its checksum, the pages it fed and the answers of both rounds.

In a project that has not yet moved to this layout, the two folders are `sys42/spec/raw/captured/` and `sys42/spec/raw/sources/`.

**Distinguish from.**
- *[[DT-038-inbox|Inbox]]*: sources that still await Capture.
- *Wiki*: the typed pages the agent writes from the sources. The archive holds the evidence those pages cite.
