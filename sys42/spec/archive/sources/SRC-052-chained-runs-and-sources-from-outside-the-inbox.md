---
id: SRC-052
type: source
title: Chained runs and sources from outside the inbox
status: captured
created: 2026-12-12
updated: 2026-12-12
tags: [source]
source-type: document
origin: archive/captured/chained-runs-and-sources-from-outside-the-inbox.md
captured: 2026-12-12
sha256: 083c2eecf40be1ac607e56e597e21a5938dce0f1632a9a6d6c746b8820b1432c
captured-pages: ["[[FR-057-capture-a-source-that-is-not-yet-in-the-inbox]]", "[[FR-058-run-several-loops-from-one-request]]", "[[FR-043-capture-a-source]]", "[[ACT-001-capture]]"]
---

# Chained runs and sources from outside the inbox

Peter Gerstbach's note: how a source that is not in the inbox gets captured, how one request runs several loops, and what a "short" run may shorten.

## Closing round
1. Is an approved raw file committed at once? → Yes, as a commit of its own, `Source: <title>`, before the opening round ([[FR-057-capture-a-source-that-is-not-yet-in-the-inbox]]).
2. Which goal do the two stories serve? → Both serve [[GOAL-002-reliable-specifications-faster]].

## Decisions in the opening round
- The loops get no short version of their own.
- When there is only a conversation, the agent may write a note from it; the human approves it before the opening round.
- "Capture GitHub issue #1" runs the same way: a raw file, shown and approved, then the opening round.
- For the comments of an issue the skill asks whether they go in, and may propose a summary.
- Two stories, both Should: [[FR-057-capture-a-source-that-is-not-yet-in-the-inbox]] and [[FR-058-run-several-loops-from-one-request]].

## Later decision
- The agent shows the text in the chat and creates the file only once the human has approved it; it never puts an unapproved file into the inbox. This replaces what point 1 of the note says about writing the file first.
