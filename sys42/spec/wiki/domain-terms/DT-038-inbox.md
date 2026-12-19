---
id: DT-038
type: domain-term
title: Inbox
status: draft
created: 2026-12-19
updated: 2026-12-19
sources: ["[[SRC-057-cohesion-issue-with-two-directories-captured-and-sources]]"]
related: ["[[DT-039-archive]]", "[[DT-003-capture]]", "[[DT-029-specification-wiki]]", "[[DR-054-the-inbox-holds-pending-sources-the-archive-holds-captured-o]]"]
tags: [domain-term]
aliases: [raw]
translations: {}
bounded-context: Systems42
agreed: false
stereotype:
---

# Inbox

**Definition.** The folder of a [[DT-029-specification-wiki|specification wiki]] in which a human puts a source that awaits [[DT-003-capture|Capture]].

**In context.** The inbox is `sys42/spec/inbox/` ([[DR-054-the-inbox-holds-pending-sources-the-archive-holds-captured-o|DR-054]]). Everything in it is pending: when Capture has processed a source, its original moves to the [[DT-039-archive|archive]]. The human owns the inbox. An agent adds a file only after the human has approved its text ([[FR-057-capture-a-source-that-is-not-yet-in-the-inbox|FR-057]]). In a project that has not yet moved to this layout, the inbox is the top level of `sys42/spec/raw/`. The capture skill recognises "raw" as a name for the inbox until the second Starter Kit release ([[SRC-057-cohesion-issue-with-two-directories-captured-and-sources#Decisions in the opening round|opening-round decision]]).

**Distinguish from.**
- *[[DT-039-archive|Archive]]*: what Capture has processed. The inbox holds what still waits.
