# Functional requirements: separate level and notation

Proposal by Peter Gerstbach, worked out in a discussion with Claude on 2026-10-23
while reviewing PR #22 and #23, revised on 2026-10-24 after a review. Not decided
yet: to be discussed with Peter Hruschka and Gernot Starke (see ISS-019).

## Problem
The functional requirement type mixes two things in one field. `stereotype:
epic | feature | story` is the level in the hierarchy (how coarse or fine), but
"story" is also a notation (how it is written: "As a … I want … so that …").
The use case, which is a notation as well, is a separate type in its own folder
next to the FRs. That is not clean, and it does not fit FR-023, where the user
story is one notation among five.

## Proposal
One type for all functional requirements. A page says which notation it is
written in and on which level of that notation it sits.

Example: the frontmatter of one wiki page, e.g.
`wiki/functional-requirements/FR-004-….md` (an instance, written by the AI). The
fields come from the shared template `_templates/functional-requirement.md`,
which holds only this frontmatter, the same for every notation:

```yaml
id: FR-004
type: functional-requirement
notation: agile       # agile | use-case | ears | prose | report-brief | custom-…
level: feature        # one of the levels the notation defines
parent: []
building-blocks: []   # assignment to building blocks, a way to structure (FR-005)
goal: []
```

`parent`, `building-blocks` and `goal` are independent of the notation.

### Building blocks: assignment and traceability are two statements
- `FR.building-blocks:` says "this requirement concerns these building blocks".
  Not ownership: it structures the requirements and is set when the requirement
  is captured.
  FR-020 to FR-022 (block-scoped IDs, moving a requirement, sub-indexes) need it
  on the requirement.
- `BB.drivers:` (PR #23) says "this block answers that requirement". It is
  traceability and is kept on the building block.
- We keep both. They are different statements, not the same edge stored twice.
- A use case additionally names exactly one `scope-building-block:`: its system
  under discussion (FR-005). It is a field of the use-case notation.

## A notation is one file, and that file is the template
Each notation is one file in `_templates/notations/`. There is no separate
template: the notation file *is* the page template.

- Its frontmatter defines the notation: its levels, the extra fields it adds to
  the shared frontmatter, and the anchors whose checklists Inspect applies.
- Its body is the page body the AI writes. Each section is marked with the
  levels it applies to; the AI keeps only the sections for the page's level.
- A short comment at the top tells Capture how to write in this notation.

So a page is put together from two files: the shared frontmatter
(`_templates/functional-requirement.md`) and the body of its notation file.

Every notation also supplies a rationale, because FR-024 to FR-026 ask for one:
agile uses the story's "so that" clause; the other notations have a Rationale
section.

Example: `_templates/notations/agile.md` (a product file, shipped to every
project):

```markdown
---
type: notation
name: agile
levels: [epic, feature, story]   # coarse to fine; not the depth in the parent graph
fields: []                       # extra frontmatter fields; none for agile
anchors:
  - user-story-format
  - {name: INVEST, levels: [story]}
  - {name: acceptance-criteria, levels: [story]}
---

<!-- Capture: epics and features name an outcome (noun phrase); stories are
     verb + object. Every level gets the story sentence; problem, metric and
     scope only on epics and features; acceptance criteria only on stories. -->

# {{title}}

<!-- levels: epic, feature, story -->
## Story
As a [[STK-...]] **<role>** I want **<goal>**, so that **<benefit>**.

<!-- levels: epic, feature -->
## Problem / goal
<the user and business problem this addresses>

<!-- levels: epic, feature -->
## Success metric
<how we know it worked, framed via [[PAM]] / [[SMART]]>

<!-- levels: epic, feature -->
## Scope
in: <…> · out: <…>

<!-- levels: story -->
## Acceptance criteria
- Given <context> when <action> then <observable outcome>.

<!-- levels: epic, feature, story -->
## Open points
<ambiguities, missing children, untestable criteria>
```

A page on level `story` gets Story, Acceptance criteria and Open points; a page
on level `epic` gets Story, Problem / goal, Success metric, Scope and Open
points. `use-case.md` has the same shape with levels `[kite, sea, fish]`, extra
fields such as `primary-actor` and `scope-building-block`, and sections such as
Main flow, Extensions and Minimal guarantee, marked per level.

Shipped notations:

| Notation | Levels |
|---|---|
| agile | epic, feature, story |
| use-case | kite, sea, fish (Cockburn goal levels; see Open questions) |
| ears | feature, requirement |
| prose | feature, requirement |
| report-brief | to be defined (FR-027) |

- Level names are the keys. No separate label, depth or role. The order in the
  list is coarse to fine; it is not the depth in the parent graph. A page may
  skip a level: an agile story can hang directly under an epic.
- Renaming or adding a level: pages are always created and maintained by the AI,
  so it updates `level:` on the affected pages in one commit, with an explicit
  old-to-new mapping. That satisfies FR-004 ("rename or add a level later,
  existing requirements keep their place").
- Which notation a new page gets: an explicitly chosen notation wins; otherwise
  the notation of the building block it is captured for (FR-019); otherwise the
  project default (`agile`). If several building blocks imply different
  notations, Capture asks. The result is stored in `notation:`; changing the
  configuration later never rewrites existing pages silently.

## Notations as subclasses
Conceptually, a notation is a subclass of the functional requirement: FR is the
base class with the shared fields, each notation adds its own fields and
sections (use case: actor, scope building block, main flow, extensions, minimal
guarantee; story: role / want / benefit, acceptance criteria). On the page it
stays one field (`type: functional-requirement` plus `notation:`), so everything
that needs all FRs (hierarchy, story map, goal coverage, dashboard) filters on
one type.

## Meta definition
How the metamodel (PR #22) would describe this. The definitions change little,
but readers, lint, workflows and dashboard projections have to follow.

**1. Meta-metamodel: add `notation`, retire `altitude-scale`.** Still seven
constructs. The two serve different purposes: a notation's ordered levels do not
make levels of different notations equivalent (a feature is not a sea-level use
case), and this proposal needs no such comparison. New section in
`_system/metamodel/meta-metamodel.md`:

```markdown
## 6. `notation` — a way to write instances of a type, with its levels
A subclass of a type: it adds fields and defines the page body. Its instances
are the files in `_templates/notations/`; each file is notation definition and
page template at once, so there is no copy in `_system/metamodel/`.

| key | meaning |
|-----|---------|
| `name` | the value pages carry in `notation:` |
| `extends` | the type it specializes, e.g. `functional-requirement` |
| `levels` | ordered list, coarse to fine; the values pages carry in `level:` |
| `fields` | extra frontmatter fields, same shape as a type's `fields` |
| `anchors` | checklist references: a name for all levels, or `{name, levels}` for some |
| body | the page template; each section marked `<!-- levels: … -->` |

Files named `custom-*.md` in `_templates/notations/` are project notations:
never shipped, overwritten or harvested.
```

Field definitions get one new key, `values-from`: a field takes its allowed
values from somewhere else instead of listing them.

**2. FR type page: notation and level instead of stereotype.**
`_system/metamodel/types/type-functional-requirement.md`:

```yaml
---
type: metamodel
construct: type
name: functional-requirement
aliases: [type-functional-requirement, FR]
prefix: FR
folder: wiki/functional-requirements
template: _templates/functional-requirement.md      # shared frontmatter only
label: Functional requirement
block: R3
lifecycle: content
notations: _templates/notations/                     # its subclasses
fields:
  - {name: notation, kind: enum, values-from: notations, required: true,
     doc: "how the page is written; one of the notation files"}
  - {name: level, kind: enum, values-from: notation.levels, required: true,
     doc: "a level of the page's own notation"}
  - {name: parent, kind: link-list, relation: parent}
  - {name: building-blocks, kind: link-list, relation: building-blocks,
     doc: "assignment, a way to structure (FR-005)"}
  - {name: goal, kind: link-list, relation: goal}
  - {name: priority, kind: enum, values: [Must, Should, Could, "Won't"], doc: "planning, optional"}
  - {name: release, kind: scalar, doc: "planning, optional"}
  - {name: order, kind: int, doc: "planning, optional"}
anchors: [req42]
projections: [story-map, backlog-ranking, goal-coverage]
---
```

Compared with today:
- Removed: `stereotypes: [epic, feature, story]` and the field `stereotype`.
- Moved to `agile.md`: `naming` and the story-specific anchors (INVEST,
  user-story-format, acceptance-criteria).
- New: `notation`, `level`, `building-blocks`.
- `lane` belongs to the story map; it can stay for now, marked as planning.

**3. Notation file: `extends` added.** The frontmatter of
`_templates/notations/agile.md` gets one more line:

```yaml
---
type: notation
name: agile
extends: functional-requirement
levels: [epic, feature, story]
fields: []
anchors:
  - user-story-format
  - {name: INVEST, levels: [story]}
  - {name: acceptance-criteria, levels: [story]}
---
```

The use case shows what `fields` is for:

```yaml
---
type: notation
name: use-case
extends: functional-requirement
levels: [kite, sea, fish]
fields:
  - {name: primary-actor, kind: link, relation: primary-actor}
  - {name: scope-building-block, kind: link, relation: scope-building-block,
     required: true, doc: "exactly one system under discussion (FR-005)"}
anchors: [acceptance-criteria]
---
```

**What the lint checks:**
- Every FR page has a `notation` for which a file exists, and its `level` is in
  that notation's `levels`.
- A page's frontmatter keys come from the universal fields, the FR fields and
  the fields of its notation. Optional fields may be absent; required fields
  must be present and not empty.
- Every `<!-- levels: … -->` marker and every anchor's `levels` in a notation
  file names only levels of that notation.
- `extends` names an existing type, and notation names are unique.
- Missing content (e.g. no acceptance criteria on a story) is an Inspect
  finding, not something that blocks Capture.

Levels and notations are stated in one place only, the notation files; the
metamodel describes only their shape. A new notation, `custom-*.md` included,
needs no change to the metamodel.

## Custom notations
A project adds its own notation as a file named `custom-*.md`, e.g.
`_templates/notations/custom-theme-story.md` for a team that wants "Theme → Story".
Usually it starts as a copy of a shipped notation.

`make sync` mirrors the product folders and deletes files the product does not
have. Files named `custom-*.md` in `_templates/notations/` are excluded: the sync
never ships, overwrites or deletes them, and `make harvest` never takes them back
to meta. The exception applies to this folder only, not to every file whose name
starts with `custom-`.

## Use cases
- A use case is a functional requirement with `notation: use-case`. This
  follows my reading in ISS-019.
- All functional requirements, use cases included, live in one folder,
  `wiki/functional-requirements/`, because they are one type.
- New pages get the prefix `FR-`. Existing use cases keep their `UC-NNN` IDs
  when they move into the FR folder, because IDs are stable; links are updated
  and old dashboard URLs keep working. A separate prefix `UC-` for new use cases
  is an option for later; if we do that, the prefix is given when the page is
  created and the ID never changes.
- Because of that, the dashboard and other readers take the type from the
  frontmatter (`type:` and `notation:`), not from the ID prefix.
- The use case's `level:` values are mapped explicitly: `summary` → `kite`,
  `user-goal` → `sea`, `subfunction` → `fish` (as in GLO-009).
- The migration itself is part of the implementation, not of this proposal.

## Naming
"Notation", not "requirements schema": "schema" already means the wiki's schema
layer (CLAUDE.md, templates, anchors). A notation here covers how a requirement
is written and the levels it is arranged in. The glossary terms GLO-013
(requirement notation) and GLO-015 (requirements schema) need to be adjusted.

"Level", not "altitude". FR-003, FR-004, the use-case template and GLO-009 (goal
level) already say "level". "Altitude" is Cockburn's height metaphor (cloud,
kite, sea, fish, clam), which does not fit agile or EARS, and in PR #22 it means
something else: a scale to compare levels across types.

"Level" is also used for building blocks (GLO-007, building-block level). Both
are hierarchies via `parent:`, but they differ:

| | Building blocks | Requirements |
|---|---|---|
| Relation | consists of (whole and parts, composite pattern) | is refined by |
| Structure | strict tree: a part belongs to exactly one whole | graph: several parents allowed (DR-012) |
| Level is … | the depth in the tree, derived from `parent:` | a property of the requirement, stored in `level:` |
| Same shape on every level? | yes, every block is a black box | no, an epic has other sections than a story |

An epic is more than the sum of its stories (it has its own problem, metric and
scope), and a story can hang directly under an epic: depth 2, level `story`. So
the requirement level is stored, not derived. In prose, say "requirement level"
or "building-block level" where both can occur; GLO-007 should note the
difference under "Distinguish from".

## Planning fields
`priority`, `release` and `order` are planning facts, independent of the
notation. They stay optional on the FR but are not part of what defines the
type. Inspect applies MoSCoW where `priority` is used; story-mapping checks
belong to the story-map projection, not to a notation.

## Consequences
- This changes the meaning of a content type, so it needs a decision record.
- `stereotype:` is replaced by `notation:` + `level:`. Existing FR pages get
  `notation: agile` and keep their level names.
- `_system/metamodel/altitude.md` and the `altitude-scale` construct (PR #22) are
  removed, including their references in type pages, readers, lint, dashboard
  and tests.
- The metamodel in PR #22 fixes `epic | feature | story` as a closed list. With
  this proposal the FR type page would only say: `notation` is one of the
  notation files, and `level` is one of its levels. The lint checks both.
- The dashboard's hierarchy and goal-coverage projections depend on `epic |
  feature | story` today. They have to work with any notation, keep multiple
  parents and skipped levels, and say which notations they support; pages they
  do not support stay visible in the general FR view.

## Open questions
- **Five Cockburn levels or 2–4 levels?** FR-004 offers the Cockburn preset with
  cloud, kite, sea, fish and clam; FR-003 allows only 2–4 levels. Cockburn
  himself calls clam "too low", so it is more a warning sign than a level. Until
  this is settled, the use-case notation has kite, sea, fish.
- **Consistency rules (FR-017).** The `rule` construct from PR #22 could carry
  them, restricted by type, notation and level. Left out of this proposal while
  FR-017 and the naming question in ISS-009 are open.
- Still open from ISS-019: whether activity models stay a type or become a
  projection.

## For the implementation
- Acceptance examples: EARS Feature → Requirement; an agile story directly
  under an epic; a custom two-level notation; a use case with one scope building
  block and several assigned building blocks; a custom notation that survives
  `make sync`.
- The report-brief notation is incomplete until FR-027's metric definitions are
  covered: each metric has a stable identity, one calculation rule and a worked
  example, and reports link to it instead of repeating it. Its relation to
  glossary terms is open in ISS-020.
