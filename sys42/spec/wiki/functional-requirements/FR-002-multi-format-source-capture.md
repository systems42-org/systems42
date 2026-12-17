---
id: FR-002
type: functional-requirement
title: Capture a source in the format it arrives in
status: draft
created: 2026-10-07
updated: 2026-12-17
sources: ["[[SRC-004-additional-requirements]]", "[[SRC-007-team-meeting-2026-10-12]]"]
related: ["[[STK-001-business-analysts]]", "[[STK-002-requirements-engineers]]", "[[DT-002-starter-kit]]", "[[FR-014-capture-a-meeting-transcript]]"]
tags: [functional-requirement]
aliases: [Multi-format source capture]
stereotype: agile
level: feature
parent: []
priority: Must
lane: backbone
order:
goal: ["[[GOAL-002-reliable-specifications-faster]]", "[[GOAL-003-current-spec-at-near-zero-maintenance]]"]
---

# Capture a source in the format it arrives in

## Story

As a [[STK-001-business-analysts|business analyst]] I want **to capture sources
in the formats they actually arrive in**, so that **no requirement knowledge is
lost to a format barrier**.

**Formats and priority** (> follows [[MoSCoW]]):
- **Text documents** (Markdown, Word, PDF) — **Must**
- **Graphics** (diagrams, whiteboard photos) — **Should**
- **PowerPoint slides** — **Should**
- **Audio** (e.g. interview recordings) — **Could**; needs transcription first,
  a capability of its own.

The feature's overall priority is Must because text capture is; to be split into
one story per format as the backlog grows.

## Hierarchy

- **Parent:** none.
- **Children:** none yet.

> [!note] Open points
> - Source lists inputs as "various kinds of text documents, graphics,
>   PowerPoint slides, audio files, …" ([[SRC-004-additional-requirements|SRC-004]]);
>   the human classified them as requirements on the capture capability, not scope.
