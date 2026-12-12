---
id: FR-057
type: functional-requirement
title: Capture a source that is not yet in the inbox
status: draft
created: 2026-12-12
updated: 2026-12-12
sources: ["[[SRC-052-chained-runs-and-sources-from-outside-the-inbox]]"]
related: ["[[DT-003-capture]]", "[[ACT-001-capture]]", "[[CON-001-human-decides-agent-proposes]]"]
tags: [functional-requirement]
stereotype: agile
level: story
parent: ["[[FR-043-capture-a-source]]"]
building-blocks: ["[[BB-006-loop-skills]]"]
priority: Should
lane: backbone
order:
goal: ["[[GOAL-002-reliable-specifications-faster]]"]
delivery: implemented
delivery-checked: 2026-12-12T18:36:27+01:00
---

# Capture a source that is not yet in the inbox

## Story

As a [[STK-002-requirements-engineers|requirements engineer]] I want **to name a source that is not a file in the inbox, such as a GitHub issue**, so that **it is captured without me copying it by hand**.

**Acceptance criteria.** > follows [[acceptance-criteria]]

- **Given** a source that is not a file in the `sys42/spec/raw/` inbox, such as a GitHub issue, a pull request, a URL or pasted text, **when** the human asks to capture it, for example "capture GitHub issue #1", **then** the agent writes it into the inbox with its original text unchanged and a header that names where it came from and when it was copied.
- **Given** an issue or pull request with comments, **then** the agent asks whether they go into the file in full, as a summary or not at all. It may propose a summary, and a summary is marked as one.
- **Given** only a conversation, **when** the human asks to capture what was discussed, **then** the agent writes a note from it whose header says that the agent wrote it.
- The agent shows the file's path and full text and starts the opening round only after the human has approved it. The human may change it first.
- The agent commits the approved file on its own, subject `Source: <title>`, before the opening round ([[SRC-052-chained-runs-and-sources-from-outside-the-inbox|SRC-052]], closing round).
- An approved file counts as the human's source and is not edited again.

## Hierarchy

- **Parent:** [[FR-043-capture-a-source|FR-043]].
- **Children:** none.

> [!note] Open points
> None.
