---
id: FR-015
type: functional-requirement
title: Redact a meeting source before capture
status: draft
created: 2026-10-13
updated: 2026-12-19
sources: ["[[SRC-007-team-meeting-2026-10-12]]"]
related: ["[[FR-002-multi-format-source-capture]]", "[[FR-014-capture-a-meeting-transcript]]", "[[DR-008-raw-inbox-ingested-archive]]", "[[CON-001-human-decides-agent-proposes]]", "[[STK-008-founders-and-maintainers]]"]
tags: [functional-requirement, idea]
aliases: ["Prepare and redact a meeting source before it enters raw"]
stereotype: agile
level: story
parent: []
priority: Won't
lane: platform
order:
goal: []
---

# Redact a meeting source before capture

## Story

> follows [[user-story-format]], [[INVEST]]

As a [[STK-001-business-analysts|business analyst]] I want **to have meeting
notes or recordings transcribed and to redact parts of them with little effort
before the result goes into the inbox**, so that **confidential content —
customer data, off-the-record parts — is never stored, and not the whole
conversation ends up in the repository**.

**Acceptance criteria.** > follows [[acceptance-criteria]]
- Given a meeting recording or raw notes, when I prepare it, then I get a
  markdown transcript ready for the inbox.
- Given passages that look like sensitive data, then they are marked and
  I decide per passage whether to keep or redact it.
- Given I finish, then only the redacted version is written; the unredacted
  input is not stored.

## Hierarchy

- **Parent:** none. It runs before capture, outside the wiki
  ([[DR-008-raw-inbox-ingested-archive|DR-008]]).

> [!note] Open points
> - Won't for now: wanted, but other work is more important.
> - Should Systems42 offer helpers that prepare a source before it enters
>   `raw/` at all? Such helpers could be added without end.
