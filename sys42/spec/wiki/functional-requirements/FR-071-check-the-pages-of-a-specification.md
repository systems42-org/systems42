---
id: FR-071
type: functional-requirement
title: Check the pages of a specification
status: draft
created: 2026-12-31
updated: 2027-01-02
sources: ["[[SRC-065-a-use-case-for-resolve-and-what-we-check-on-the-pages]]"]
related: ["[[DT-028-rule]]", "[[FR-041-check-the-metamodel-for-consistency]]", "[[FR-048-record-roadmap-entries]]", "[[FR-031-track-requirement-delivery]]", "[[FR-068-name-the-actors-and-the-scope-of-a-use-case-in-fields]]"]
tags: [functional-requirement]
stereotype: prose
level: requirement
parent: ["[[FR-017-define-consistency-rules-as-checkable-guardrails]]"]
implemented-by: ["[[BB-003-metamodel-check]]"]
priority: Should
lane: backbone
order:
goal: ["[[GOAL-002-reliable-specifications-faster]]"]
delivery: implemented
delivery-checked: 2027-01-02T20:51:52+01:00
---

# Check the pages of a specification

## Rationale

A breach of these rules hides a page, a relation or a gap without any error
message. Each [[DT-028-rule|rule]] stands here with its reason, so that a
maintainer can judge whether it is still needed.

## Requirement

The lint checks every page of a specification against the rules below and
reports every breach. A new rule for pages gets its line and its reason here
first. Then the lint follows.

### Readable pages

- **P1 The frontmatter can be read and stands there once**
  - **Why:** every other check skips a page it cannot read.
- **P2 The ID has the prefix of its type and exists once**
  - **Why:** two branches can give the same number to different pages, and Git reports no conflict ([[ISS-017-id-allocation-across-parallel-branches|ISS-017]]).
- **P3 A page has only the fields of its type and stereotype, and the required ones are filled, also those every page needs, such as the title** ([[SRC-065-a-use-case-for-resolve-and-what-we-check-on-the-pages#Closing round|closing round]])
  - **Why:** the metamodel is the only statement of the schema ([[DR-035-explicit-metamodel|DR-035]]).
- **P4 The status is one the type allows**
  - **Why:** a page with an invented status is missing from every list by status.
- **P5 Dates are valid**
  - **Why:** otherwise nobody sees what is out of date.
- **P6 An Issue has a date in `resolved:` when it is `resolved` or `wontfix`, and only then**
  - **Why:** otherwise status and date contradict each other.

### Links

- **P7 Every wikilink leads to a file**
  - **Why:** a file moved or deleted outside Obsidian breaks its links, and nobody notices ([systems42#214](https://github.com/systems42-org/systems42/issues/214)).
- **P8 A relation field names a page by a wikilink in quotes, not by its bare ID**
  - **Why:** no tool follows a bare ID. The dashboard showed a goal without its beneficiary ([systems42#274](https://github.com/systems42-org/systems42/issues/274)).
- **P9 A page of the wiki is linked by a wikilink, not by a Markdown link**
  - **Why:** the Markdown link leads nowhere, and the build of the website stops at it ([systems42#274](https://github.com/systems42-org/systems42/issues/274)).
- **P10 A relation field links only the types the relation allows**
  - **Why:** the views are built from these links. A wrong target gives a wrong or missing entry, without an error ([systems42#154](https://github.com/systems42-org/systems42/issues/154)).
- **P11 No page cites a file in the inbox**
  - **Why:** the human moves, renames and deletes these files ([systems42#214](https://github.com/systems42-org/systems42/issues/214)).

### Content

- **P12 No placeholder of a template is left**
  - **Why:** the page looks finished although something is missing.
- **P13 No measure stands without its number, such as `under X minutes`**
  - **Why:** it looks decided, but nobody can test it.
- **P14 A diagram page holds exactly one diagram, in the syntax it names**
  - **Why:** one page per unit is how every type works, and an agent has only one file to change ([[DR-042-diagrams-in-a-text-syntax-replace-activity-models|DR-042]]).

### Sources

- **P15 The original exists where the source record says, and is unchanged**
  - **Why:** the page must stay traceable to its source ([[DR-008-raw-inbox-ingested-archive|DR-008]]).
- **P16 The folder of the source records holds nothing else**, except files that Git or the operating system puts there, such as `.gitkeep`
  - **Why:** records are written by the agent, originals belong to the human ([[DR-006-provenance-records-location|DR-006]]).
- **P17 A source record has no empty section**
  - **Why:** an empty closing round means that nobody asked the open questions.

### Exceptions for source records

- **P7 and P11 do not apply to a source record**
  - **Why:** it tells what a capture did, also to pages and inbox files that are gone since.
- **P13 does not apply to a source record**
  - **Why:** it repeats what was said and sets no measure itself.

### Not in this list

- the metamodel itself: [[FR-041-check-the-metamodel-for-consistency|FR-041]]
- the roadmap: [[FR-048-record-roadmap-entries|FR-048]]
- the delivery status: [[FR-031-track-requirement-delivery|FR-031]]
- the actors of a use case: [[FR-068-name-the-actors-and-the-scope-of-a-use-case-in-fields|FR-068]]

## Acceptance criteria

- [ ] Given a page that breaks one of the rules P1 to P17, when the lint runs, then it names the page and the breach.
- [ ] Given a specification that keeps all rules, when the lint runs, then it reports no breach of them.

## Hierarchy

- **Parent:** [[FR-017-define-consistency-rules-as-checkable-guardrails|FR-017]].

> [!note] Open points
> None.
