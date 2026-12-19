---
id: SRC-047
type: source
title: Record roadmap entries
status: captured
created: 2026-12-06
updated: 2026-12-06
tags: [source]
source-type: document
origin: archive/captured/record-roadmap-entries.md
captured: 2026-12-06
sha256: 07a89a9c3b42fdd7a4a3196530ea467218862bb73ef7fdcf44bb258309fdd9cf
captured-pages: ["[[FR-048-record-roadmap-entries]]", "[[DR-046-roadmap-owns-release-assignments]]"]
---

# Record roadmap entries

Approved source for planning deliverables and their timing, responsibility, and resource dependencies in R5 (Roadmap).

## Closing round

1. Is R5 (Roadmap) a Must or a Should? → Must.
2. How is the legacy release field retired? → Match release keys exactly and remove the old field after successful migration. Stop with a list of the affected pages for ambiguous matches and named releases on epics or features.
3. What rule applies to release entries? → Mark releases explicitly. A story belongs to at most one release. Metamodel lint reports duplicate assignments. Drop the additional scenario for references from other roadmap entries.
4. Which projections consume roadmap release assignments? → Story map and backlog ranking. Meta checks their declarations and the dashboard verifies the rendered grouping.
5. How are mixed delivery precisions ordered? → Use the period start for sorting, preserve the displayed precision, and put entries with open timing last.
6. What scope can a release assign? → A whole functional requirement or a named use-case slice, such as its main flow or an extension. Distinct slices can go into different releases. Assigning the same scope twice, including a whole use case and one of its slices in different releases, is a conflict. This refines the earlier story-only wording in answer 3.
7. Can a release assign pieces of a user story? → Assign user stories only as whole requirements. For a Sea- or Fish-level use case, allow a whole use case or one main flow or directly listed extension per assignment. Separate slice assignments may share a release. Report missing slices in metamodel lint and label slices in each release of a split use case in the dashboard. Stop migration before writing when a named legacy release targets an unsupported requirement.
8. Are release assignments limited to built-in stories and use cases? → No. A whole FR is eligible at any directly implementable level declared by its stereotype, including custom ones. A part can be assigned if its stereotype supports implementation in slices and that part can be identified. Use Cases are an example of slice support. This clarifies the scope of answer 7.

## Decisions while grilling

- R5 (Roadmap) owns release assignments. The story map derives each story's release from its assignment in the roadmap.
- Migrate named legacy `release` values once. Link the stories to matching release entries and create draft entries for missing releases, with unknown dates and responsibility left open. Empty values, `backlog`, and `unscheduled` stay unplanned.
- Preserve the precision of planned delivery timing as day, month, quarter, or year. Leave the date open if it is unknown.
- A roadmap entry may name one responsible person or team. Link the existing stakeholder or team resource when there is a page, or name the person or team in prose. Record resource dependencies separately through `uses`.
- Each story may belong to at most one planned release. Systems42 reports duplicate assignments.
