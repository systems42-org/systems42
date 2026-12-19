---
title: Derive requirements from existing implementations
author: Peter Gerstbach
date: 2026-10-31
updated: 2026-11-21
origin: Discussion with Claude and ChatGPT after the Implement stabilization review
---

# Derive requirements from existing implementations

Idea of 2026-10-31, extended on 2026-11-21 with the top-down approach and
the first trial (see *Update 2026-11-21* at the end). Working name:
**archeology** (earlier: reverse engineering or inventory). The purpose is to understand an existing system, not rebuild it.

## Purpose

Code could complement interviews, documentation and tickets when adopting
Systems42 for an existing product. It may also reveal unspecified behavior in
Systems42 itself; the extent of that gap has not been measured.

## Three cases

| Starting point | Handling |
|---|---|
| Requirement and implementation exist; evidence is missing | Verify through Implement and backfill delivery |
| Implementation exists; requirement is missing | Investigate behavior and propose requirements |
| Implementation conflicts with documented intent | Report the deviation for a human decision |

## First trial

1. Select one bounded function with potentially undocumented behavior.
2. Read its code, tests, documentation and related requirements.
3. Record findings against a fixed commit and specific file paths. Distinguish
   behavior observed in executed checks from conclusions inferred by reading.
4. Classify the behavior as covered, missing or conflicting with requirements.
5. Have the human confirm which proposed criteria express intended behavior;
   preserve uncertainty and rejected interpretations explicitly.
6. Save the findings as an immutable report in `raw/`, then use Capture and
   grilling for the selected, reviewed material. Verify delivery separately.

Limit the first trial to functional requirements. Architecture extraction is
later work; it must also distinguish observed structure from intended design.

## Rules

- Existing behavior may be a bug, compromise or obsolete feature. Derivation
  alone neither makes it a requirement nor proves delivery.
- Do not invent goals, stakeholder needs or rationale. Obtain supporting
  sources or human input; label remaining assumptions explicitly.
- Avoid circular evidence. Criteria and tests derived from the same code can
  repeat the same misunderstanding. Establish intended behavior through human
  confirmation or independent documentation, then verify it with suitable
  checks. An existing test is not automatically independent evidence.
- Start with a fixed-revision report as the source. An existing Source record
  can reference that report and its hash; a new code-provenance schema is not
  necessarily needed for the trial.

## Timing

Default: finish Implement stabilization (Phase 1), then try this manually with
existing tools. Introduce a skill only if repeatable work justifies it. A real
existing-code project may justify reprioritizing the trial; Phases 2 and 3 are
not prerequisites.

Before designing the trial, review the historical `retro` and `code-first`
proposals in `drafts/implement-merged.md` on `implement-drafts`. They are design
background, not assumed capabilities of the current loop.

## Update 2026-11-21: top-down archeology and the first trial

### Abstraction, not duplication

Requirements and architecture are both **abstractions** of the code. Code
already says exactly what the system does, and code comments already say how.
Archeology must not repeat either in the wiki. It introduces abstractions:
the capabilities, boundaries, building blocks and qualities that the code
implements but never names as such.

A finding is at the right level of abstraction when:

- it would **survive a refactoring** that keeps the behaviour (renaming a
  function, moving a file, or splitting a module does not change it);
- it names **what and why**, not how. "Readers can follow a statement back to
  its source" is a requirement; "`/source/<stem>` renders the
  `raw/sources/` record" is code;
- it is **shorter than the code** it stands for and groups many code
  elements under one name.

A finding that fails these tests is either too low (cut it, or lift it to the
capability it serves) or a sign that the abstraction is still missing (a gap).

### Top-down with a depth limit

Archeology builds the requirements hierarchy **from the top down** and stops
at a chosen depth. It does not invent low-level detail. What it cannot back up
becomes a **gap**: a question for the human. Gaps are ordered top-down too:
"feature X has no goal that explains it" ranks above "endpoint Y has no
story".

Code is reliable evidence at the bottom of the hierarchy and weak evidence at
the top. So there are two different ways to fail:

| Level | What code can show | Main risk | Handling |
|---|---|---|---|
| Goals, stakeholders, rationale | Nothing | Making things up | Never derive them. Ask the human, with the code's clues |
| Context, external interfaces, constraints | A lot: clients, configuration, technology stack | Low | Start here. These are visible facts |
| Building blocks level 1, epics and features | Modules, dependencies, routes, commands, screens | Treating what the code does as what was intended | Propose them, labelled "observed, not confirmed" |
| Quality requirements | Hints: timeouts, retries, caches, sanitising | No business measure behind them | Only candidate scenarios. The measure is a gap |
| Decision records | Only the option that was chosen | Fails the "real choice" test | Do not write decision records. Ask "why X?" instead |
| Stories, criteria, use-case slices | Everything | Flooding the wiki and circular evidence | Only for a scope the human selects |

Rules added by this update:

- **Abstract, never copy.** No wiki page restates code, file lists, route
  lists or code comments. Code names may appear as evidence in the report,
  never as the content of a requirement or a building block.
- **Look at the wiki first.** Dig where the wiki is empty or thin, not where
  it is already rich.
- **Label every finding with its evidence:** *observed* (a check ran), *read*
  (inferred from reading the code) or *assumed*.
- **Aim for at least one observed check** for every constraint the dig
  touches.
- **Requirement IDs cited in code are trace claims, not proof.** Resolve each
  against the right wiki and report wrong, foreign and dangling references.
- **Documentation written alongside the requirements is not independent
  evidence.** Treat a README that cites requirement IDs like a code comment.
- **Text search is a weak coverage oracle.** Comparing features with
  requirements needs a human pass.
- **The output is a report at a fixed revision, not wiki pages.** The human
  answers the gaps, then selects what goes to Capture. Capture stays
  grill-gated.
- Where an agent-written report lives (the `raw/` inbox or a separate folder)
  is still open.

### First trial: the dashboard code

The trial ran on `systems42-dashboard` at commit `8b98d1a`, top-down to
level 1. Report:
`systems42-dashboard/raw/archeology-trial-dashboard-8b98d1a.md`.

Results:

- **One observed check confirmed a constraint.** Requesting every GET route
  with the Flask test client changed no file, so "the dashboard never writes
  to the wiki" holds.
- **The levels that were empty in the wiki gave the most value.** The wiki
  had no context page, external interfaces or building blocks. The code
  showed five external neighbours and eight level-1 building-block
  candidates. The large web module was not split into level-2 blocks, because
  that is a design choice the code cannot settle.
- **Two quality topics had no requirement:** safety against hostile wiki
  content, and working offline at runtime.
- **About ten routes had no functional requirement** naming them. The
  trial still listed them by route, which is code, not abstraction. Before
  Capture they must be lifted to the capabilities they serve (for example
  "follow a statement to its source", "see the architecture views").
- **Requirement IDs in the code pointed into three wikis without a
  namespace.** Some resolved to a different requirement with the same ID.
  Three decision records cited in the code had been deleted when the
  dashboard requirements moved out of meta, and were never re-created.
- **The depth limit worked.** About twenty findings, each a question a human
  can answer in a minute. One level deeper would have produced hundreds of
  story candidates that only restate the code.

### Timing, revisited

The earlier default was a manual trial first and a skill only once the work
proved repeatable. The trial showed a repeatable procedure: orient on the
wiki, pin a revision, dig top-down to the depth limit, run at least one check,
resolve cited IDs, and report gaps as questions. The next step is to turn it
into a skill through Capture and Implement.
