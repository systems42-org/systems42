---
id: FR-057
type: functional-requirement
title: Capture a source that is not yet in the inbox
status: draft
created: 2026-12-12
updated: 2026-12-14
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
delivery-checked: 2026-12-14T16:08:01+01:00
---

# Capture a source that is not yet in the inbox

## Story

As a [[STK-002-requirements-engineers|requirements engineer]] I want **to name a source that is not a file in the inbox, such as a GitHub issue**, so that **it is captured, or saved in the inbox to capture later, without me copying it by hand**.

**Acceptance criteria.** > follows [[acceptance-criteria]]

- **Given** a source that is not a file in the `sys42/spec/raw/` inbox, such as a GitHub issue, a pull request, a URL or pasted text, **when** the human asks to capture it, for example "capture GitHub issue #1", **then** the agent shows in the chat the raw file it proposes: its name, a header that says where the text came from and when it was copied, and the original text unchanged.
- **Given** an issue or pull request with comments, **then** the agent asks whether they go into the file in full, as a summary or not at all. It may propose a summary, and a summary is marked as one.
- **Given** only a conversation, **when** the human asks to capture what was discussed, **then** the agent writes a note from it whose header says that the agent wrote it.
- The agent creates the file in the inbox only when the human asks for it, and only after the human has approved the text in the chat. The human may change it first. It never puts an unapproved file there.
- **Given** that the human asks only for the file, for example "put a proposal for X into `raw/`, we'll capture it later", **when** they have approved its text, **then** the agent creates and commits the file and stops; Capture runs later ([Gernot Starke on PR 204](https://github.com/systems42-org/systems42/pull/204#issuecomment-7668083715)).
- A file the human put into the inbox is captured as usual.
- The agent commits the approved file on its own, subject `Source: <title>`, before the opening round ([[SRC-052-chained-runs-and-sources-from-outside-the-inbox|SRC-052]], closing round).
- An approved file counts as the human's source and is not edited again.

## Hierarchy

- **Parent:** [[FR-043-capture-a-source|FR-043]].
- **Children:** none.

> [!note] Open points
> None.
