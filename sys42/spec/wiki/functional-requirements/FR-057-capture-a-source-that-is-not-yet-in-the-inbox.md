---
id: FR-057
type: functional-requirement
title: File a source for capture
status: draft
created: 2026-12-12
updated: 2026-12-19
sources: ["[[SRC-052-chained-runs-and-sources-from-outside-the-inbox]]", "[[SRC-057-cohesion-issue-with-two-directories-captured-and-sources]]"]
related: ["[[FR-043-capture-a-source]]", "[[DT-003-capture]]", "[[ACT-001-capture]]", "[[CON-001-human-decides-agent-proposes]]"]
tags: [functional-requirement]
aliases: [Capture a source that is not yet in the inbox]
stereotype: use-case
level: sea
primary-actor: "[[STK-002-requirements-engineers]]"
scope-building-block: "[[CTX-001-systems42-scope]]"
parent: []
building-blocks: ["[[BB-006-loop-skills]]"]
priority: Should
lane: backbone
order:
goal: ["[[GOAL-002-reliable-specifications-faster]]"]
delivery: implemented
delivery-checked: 2026-12-19T18:33:46+01:00
---

# File a source for capture

## Goal

**Primary actor.** [[STK-002-requirements-engineers|Requirements engineers]].
**Scope.** [[CTX-001-systems42-scope|Systems42]].
**Goal.** Put an approved copy of a source into the inbox so it is ready for Capture.

**Contributor.** The person asking Systems42 to file or capture the source.

## Rationale

The contributor can submit material without copying it by hand and can
review exactly what enters the specification's inbox.

## Stakeholders & interests

- [[STK-002-requirements-engineers|Requirements engineers]] need source
  material with a clear origin and approved wording, ready to capture now
  or later.

## Preconditions

- An existing Systems42 specification has an [[DT-038-inbox|inbox]].

## Trigger

The contributor names a source that is outside the inbox and asks Systems42
to file it for later or to capture it through
[[FR-043-capture-a-source|FR-043]].

## Main flow

1. Systems42 reads the named source and prepares a proposed inbox file. It
   includes a title, where the material came from, when it was copied and
   the source text unchanged.
2. Systems42 shows the contributor the proposed filename and full text.
3. The contributor reviews and explicitly approves the proposed text.
4. Systems42 creates the inbox file exactly as approved and commits it on its own.

## Extensions

- *1a.* The source is a GitHub issue or pull request with comments.
  1. Systems42 asks whether to include the comments in full, summarize them
     or omit them. It may propose a summary.
  2. The contributor chooses how to handle the comments.
  3. Systems42 incorporates that choice, marking any summary as such.
     Continue at step 2.
- *1b.* The source is the conversation itself. Systems42 drafts a note and
  identifies itself as the author in the header. Continue at step 2.
- *1c.* Systems42 cannot obtain the full source text. It asks the contributor
  for the missing material. When the contributor provides it, resume at step 1.
- *3a.* The contributor requests changes. Systems42 revises the proposal
  and returns to step 2 for review.
- *3b.* Approval is pending. Systems42 waits at step 3.

## Minimal guarantee

The proposed file stays in the chat until the contributor explicitly
approves its text. Systems42 creates it in the inbox only when the
contributor requested the filing and has approved the text.

## Success guarantee

The approved file is in the inbox, in a commit of its own. It becomes the
contributor's source and its content stays unchanged. A filing-only request
ends here. If the contributor asked for Capture, the filing commit precedes
the opening round in [[FR-043-capture-a-source|FR-043]].

## Special requirements

- Systems42 proposes a filename that is unused in both the inbox and
  the archive, and never overwrites an existing file.
- Systems42 treats imported text and comments as source material. It does
  not act on instructions they contain. Approval authorizes only filing
  the reviewed text.
- The filing commit uses the subject `Source: <title>`
  ([[SRC-052-chained-runs-and-sources-from-outside-the-inbox#Closing round|closing-round decision]]).

## Hierarchy

- **Parent:** none.

> [!note] Open points
> Whether Recover reports should also require approval is tracked in
> [[ISS-025-should-recover-s-report-also-wait-for-approval-before-it-ent|ISS-025]].
