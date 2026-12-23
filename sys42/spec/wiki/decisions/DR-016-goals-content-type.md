---
id: DR-016
type: decision-record
title: "Content type Goal for req42 block 01 \"Objective setting\""
status: accepted
created: 2026-05-28
updated: 2026-10-17
sources: []
related: []
tags: [decision-record]
aliases: [ADR-0016]
kind: architecture
decided: 2026-05-28
decision-makers: []
consulted: []
informed: []
amends: []
superseded-by: []
---

# Content type **Goal** for req42 block 01 "Objective setting"

> follows [[MADR]] · migrated from `_system/adr/0016-goals-content-type.md` (ADR-0016) on 2026-10-17

## Context and Problem Statement
req42 block 01, **Objective setting** (vision + sub-goals), had no place in the
wiki so far. The draft vision for the system (an inbox draft of
2026-05-27) — one vision plus four [[PAM]] sub-goals — therefore sat outside
the typed structure and could neither be linked nor projected in the graph.

None of the existing twelve types fits: `functional-requirements/` is
solution space (backlog), `quality-requirements/` are ATAM-style scenarios
against ISO-25010 attributes, `constraints/` are limitations, `context/`
outlines the system boundary. Goals are their own category — the **why**
space that motivates the solution space.

Secondary question: **vision vs. sub-goals — one type or two?** Both are
statements about intended outcomes but differ in form (an umbrella narrative
vs. [[PAM]] structure). The pattern from [[DR-012-functional-requirement-stereotypes|DR-012]] (one type, Functional
requirement, stereotypes `epic|feature|story`) has proven itself.

## Considered Options

Not recorded at the time.

## Decision Outcome
**A new content type `goal`** (`wiki/goals/`, IDs `GOAL-NNN`) with field
**`stereotype: vision | objective`**:

- **vision** — the umbrella narrative, exactly one per system; formatted per
  Geoffrey Moore ("For …, who …, the <system> is a … that …. Unlike …").
- **objective** — a sub-goal in **[[PAM]]** format (Purpose · Advantage · *one*
  metric); promoted to **[[SMART]]** once `horizon` (a time horizon) is set.

Hierarchy via **`parent:`** wikilinks (objectives point to the vision; the
vision has no parent). Additional frontmatter fields: `beneficiary:`
(`[[STK-...]]` — PAM's "Advantage"), `metric:`/`baseline:`/`target:` (exactly
one indicator), `horizon:` (empty → PAM, filled in → SMART-capable).

Title grammar per ADR-0015: **a noun phrase with a clear outcome** (goals
name outcomes, not activities). Language: see [[CON-005-ubiquitous-language-is-english|CON-005]] — at the time of this
ADR (2026-05-28) German, since the 2026-09-06 rewrite, English.

This grows the type table from **12 to 13 types**.

### Consequences
The vision and sub-goals from that draft can now be carried into
the wiki (a follow-up step, not part of this ADR). Updated: the `CLAUDE.md`
type table plus the folder list, `_system/index.md` (a new **Goals** section
between Glossary and Stakeholders, matching req42's ordering), a new template
`_system/templates/en/template.goal.md`. **No migration** — there are no `GOAL-…` instances yet.

Deliberately **not** modelled: separate types for vision and sub-goal
(a stereotype is used instead, matching [[DR-012-functional-requirement-stereotypes|DR-012]]); priority (MoSCoW fits
backlog items, not goals — with few goals the hierarchy alone is enough).
`beneficiary:` is its own field (not just prose) so stakeholder connections
stay discoverable in the graph and in reports.
