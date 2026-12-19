# Implement — the fourth loop (v1)

*A deliberately small first version. It assumes git and lets git do the
bookkeeping. The full design — change records, snapshots, fingerprints,
guardrails, 24 scenarios — stays in `drafts/implement-merged.md` as the later
expansion stage, to be built only when v1 shows that we need it. Revised on
2026-10-24 after an external review: an explicit check baseline, partial
coverage kept through typo fixes, readiness scoped to the selected slice, a
clearer rule for re-approval, and a re-check before merging.*

---

## Why

- **Drink our own champagne.** Systems42 is built with itself (DR-028). Our
  loops — capture, inspect, clarify — all end in the spec. Nothing turns a
  requirement into a deliverable (a Claude skill, a workflow, a template, a
  script, dashboard code), and nothing records which requirements are built.
- The need already shows: FR-011 carries an ad-hoc `implemented` tag and an
  "Implemented" note, and FR-010 says "FR-011 (implemented)". Nothing keeps
  either true.
- The arc42 building blocks (FR-005, FR-007) are arriving right now through
  PR #23, harvested from a spawned project — built without any record of which
  requirements they realise. That is exactly the gap: the next work of this
  kind should go through a loop that leaves the record.

## The idea in one paragraph

A requirement carries a `delivery` field that says whether it is built, and a
`delivery-checked` date that says when that was last verified. The
implementing PR sets both, together with the deliverables, and its commits
name the requirement in a trailer. Git then answers everything else: *which
version* of the requirement was checked (the commit that last changed the two
fields), *what* was changed for it (`git log --grep`), and *whether the
requirement changed since* (`git diff` against that commit). The PR
description holds the plan and, for each acceptance criterion, the result and
its evidence. There is no new content type.

## The loop

Implement is triggered by a human who wants one or more requirements built.

1. **Pick.** The human names the requirements — by default **one story or one
   use-case slice per run** (a part of a use case, e.g. the main flow plus one
   extension), so that the plan stays readable.
2. **Ready?** The selected criteria (or steps) exist, and no open question
   blocks **them**. The agent lists every open Issue on the page, and every
   applicable quality requirement and constraint, and marks each as blocking
   or not blocking for this slice. An open question about an extension does
   not block an agreed main flow. The human confirms the list with the plan.
   If something blocks, the agent sends it to clarify; it never implements
   around a blocking question.
3. **Plan.** The agent proposes the plan in chat: a short summary first
   (which criteria, which files), then for each selected acceptance criterion
   how it will be met and how it will be checked, and what is out of scope.
4. **Approve.** The human says go, or edits the plan. Nothing is built before.
5. **Build.** On a branch `implement/<id>-<slug>`. Every commit carries the
   trailer `Implements: FR-012`. The agent goes back for approval only when
   the **outcome** changes: other criteria, a different behaviour, a new
   dependency, or behaviour being removed. Touching a file the plan did not
   name is ordinary work; the PR lists it.
6. **Check.** The agent walks every selected acceptance criterion and notes for
   each: pass, fail or not verified, and the evidence (a test, a command, a
   review). **A passing test suite is not enough:** each selected criterion
   must be demonstrably covered — for code, templates, workflows and every
   other deliverable alike.
7. **Mark.** In the same PR the agent sets `delivery: implemented` — or
   `partial`, if only a slice of a use case was built — and
   `delivery-checked: <today>` on the requirement page, and appends a log
   entry `## [YYYY-MM-DD] implement | FR-012 <title>`.
8. **Re-check before merge.** The agent brings the branch up to date with
   `main` and runs `delivery.py` for the selected requirements again. If a
   requirement page changed on `main` in the meantime, the agent checks the
   affected criteria again before the PR is merged. Git conflicts alone do not
   protect correctness: two PRs setting the same value merge without any
   conflict.
9. **Deliver.** One PR. Its description holds the approved plan and, for each
   criterion, result and evidence — including anything not verified. The human
   merges; branch protection on `main` requires a human review, so the agent
   cannot merge its own PR.

## Traceability

### The fields

```yaml
delivery: implemented          # (absent) | partial | implemented | outdated | removed
delivery-checked: 2026-10-24   # date of the last run that verified this page
```

- **(absent)** — no record. Honest wording: not "not implemented", because
  much was built before the loop existed.
- **partial** — some slices of a use case are built, not all. Which ones is
  not written on the page (that would itself change the page); the trailers
  say it: `Implements: UC-005 (slice: main flow)`. "Partial" describes the
  state of the requirement, not an activity, so it stays true when nobody is
  working on it.
- **implemented** — set by the implementing PR.
- **outdated** — set by the drift check (below): the requirement changed
  after it was last verified.
- **removed** — the requirement is deprecated and its implementation was
  removed (or deliberately kept, with a note).

`delivery` is separate from `status`: status says how mature a requirement
is, delivery says whether it is built. An `accepted` requirement can be
unbuilt; a `draft` one can be built (everything is draft for now, CON-003).

### The baseline

The **baseline** of a requirement is the last commit that changed its
`delivery` or `delivery-checked` line. Every run sets `delivery-checked`, so
the baseline moves with every verification — also when the value itself stays
the same (a second slice that leaves `partial` as `partial`, or a re-check of
something already `implemented`). Because the baseline is a change in the
page's content, not a commit trailer, it survives every merge strategy:
squash, rebase or merge commit. The evidence belongs to the PR that made that
commit.

### What git answers

| Question | Answer |
|---|---|
| Which version of FR-012 was last checked? | the page at its baseline commit |
| What was changed because of FR-012? | `git log --grep "Implements: FR-012"` — commits, files, diffs |
| Why does this file exist? | `git log` on the file, and the trailers of its commits |
| Has FR-012 changed since it was checked? | `git diff <baseline> -- <page>`, ignoring the two delivery lines |
| What exactly changed? | the same diff — the delta for the next run |
| How was it planned and checked? | the PR description, found via the baseline commit |

Commit trailers can be lost in a squash merge, depending on the repository's
settings. They are a convenience for `git log --grep`, not the baseline. The
merge strategy must keep them (GitHub: squash message = PR title and
commit messages), or the PR title names the requirement too.

### The drift check

A small script, `_system/scripts/delivery.py`, run by inspect: for every page
with `delivery: implemented` or `partial`, it diffs the page against its
baseline, ignoring the two delivery lines. If anything else changed, it sets
`delivery: outdated` and reports the diff. Later a GitHub Action can run it on
every merge; v1 does not need that.

The check works per page, so a typo fix also makes a page outdated. The agent
then looks at the diff and, if there is no functional change, **restores the
value the page had at its baseline** (`git show <baseline>:<page>`) — so a
`partial` use case returns to `partial`, never to `implemented` — and sets
`delivery-checked` to today, in a commit with the trailer
`Implements: FR-012 (no functional change)`. The human sees it in the diff.

### Visibility

- **In the harness:** the agent reads the fields and runs the script.
  Capture and clarify say so when they edit a page with
  `delivery: implemented` or `partial` ("this makes FR-012 outdated") — that
  needs only the field, no script.
- **In Obsidian:** the fields in the Properties panel, searchable with
  `[delivery:implemented]` or `[delivery:outdated]`.
- **On the dashboard:** a badge per requirement and a filter, read from the
  field. Small, and a good first real run of the loop.

## Typical cases

- **A criterion is added** to an implemented story: the drift check sets it
  outdated; the diff is exactly the new criterion; the next run builds it and
  sets `implemented` again.
- **A use case is built slice by slice:** the first run sets `partial`, each
  further run names its slice in the trailer and moves `delivery-checked`,
  the last one sets `implemented`. `git log --grep "Implements: UC-005"`
  lists the slices built so far.
- **A requirement is split** with no change in behaviour: in the split commit
  the agent carries the delivery value over to both pages (with today's
  `delivery-checked`) and says "no functional change"; the human sees it in
  the diff.
- **Two requirements are merged:** the remaining one keeps its value if
  everything was built; the other one is deprecated with `delivery: removed`
  and a note "merged into …".
- **A requirement is dropped:** deprecated + `implemented` means code is
  waiting to be removed; inspect lists it. A removal PR (trailer
  `Implements: FR-013 (removal)`) removes the code and sets `removed`. The
  deprecation and the removal go in one PR.
- **A refactoring** changes no requirement, so no field changes. Its commits
  name the decision they implement (`Implements: DR-0NN`).
- **A merged PR is reverted:** the revert also reverts the fields, so the
  baseline goes back too.
- **A run crashes:** nothing reached `main`; the branch can be resumed or
  deleted.
- **Two parallel PRs** touch the same requirement: they may merge without any
  git conflict. Step 8 — update from `main`, run the script, re-check if the
  page changed — catches it.

## Packaging

The same pattern as capture:

- **`.claude/skills/implement/SKILL.md`** — thin: resolves which requirements
  are meant and enters the workflow. Its distinctive instruction: *a passing
  test suite is not enough unless the selected acceptance criteria are
  demonstrably covered.*
- **`_system/workflows/implement.md`** — owns the procedure (the loop above).
- **`_system/scripts/delivery.py`** — the deterministic part: baseline,
  drift, diff.
- **The PR description** — the record: plan, and criterion → result →
  evidence, including anything not verified.

## Kept from the full design, because they are cheap

- The plan is approved before anything is built.
- One story or use-case slice per run, and a plan that opens with a summary.
- Branch protection: the agent cannot merge its own PR.
- Capture and clarify warn when they edit an implemented requirement.

## Not in v1

All of this is designed in `drafts/implement-merged.md` and waits until v1
shows the need:

- working without git;
- a change record per run in the vault (plan and evidence visible in
  Obsidian and the dashboard, not only in GitHub);
- tracking per acceptance criterion (snapshots, fingerprints) instead of per
  page — v1 knows that a use case is `partial`, but not which criteria are
  built, except from the trailers;
- detecting code changed outside the loop, running tests on merge, an
  independent verifier;
- a GitHub Action that keeps the field current on every merge.

## Bootstrap

1. **Capture this source** (grill-gated). Expected: a feature "Implement
   requirements" with a few stories (loop, delivery fields and baseline,
   drift check, warnings in capture and clarify); glossary terms *implement*,
   *delivery*, *baseline* and *use-case slice* (Jacobson's sense, Use-Case
   2.0 — not the release slice of the story-mapping anchor); Issues for what
   the closing grill leaves open.
2. **Build v1 by hand**, in one PR: the two fields in the requirement
   templates, `_system/workflows/implement.md`,
   `.claude/skills/implement/`, `delivery.py`, the warning lines in capture
   and clarify, a `CHANGELOG.md` entry, the commit-policy row in `CLAUDE.md`.
   Branch protection is set by a human in GitHub's settings.
3. **Back-fill:**
   - FR-011: set the fields with the trailer
     `Implements: FR-011 (back-fill)`; remove the ad-hoc tag and note on
     FR-011 and FR-010. One finding to keep: FR-011's test checks nav and
     footer, not "route and search hits remain".
   - Once PR #23 (arc42 building blocks) is merged: back-fill FR-005 and
     FR-007 against what it actually delivers — probably `partial`.
4. **First real run:** the dashboard badge and filter for `delivery`.
5. **Then** whatever is left of FR-005, FR-007 and FR-006 after the
   back-fill, through the loop.

## Open questions

- **Readiness gate.** Any status with an explicit go from the human (fits
  CON-003, everything stays draft), `review` and up, or `accepted` only?
- **Which types get the fields?** Stories and use cases only, or also
  quality requirements and constraints? Do features and epics show a roll-up
  of their children instead of their own field? If the proposal to merge use
  cases into the functional-requirement type (notation + level, see
  `raw/functional-requirement-level-and-notation.md`) is adopted, the fields
  belong on that one type.
- **Field values.** Are absent / partial / implemented / outdated / removed
  enough? May stories be `partial` too, or only use cases?
- **Decision record or changelog?** The two new fields are a `CHANGELOG.md`
  entry. Do they change a type's meaning enough to need a decision record
  too?
- **Typo drift.** Should the agent restore the value for "no functional
  change" on its own (visible in the diff), or always ask first?
- **Merge strategy.** Which strategy does the repository use for implement
  PRs, and does it keep commit trailers?
- **When to move to the full design?** Which signal tells us v1 is not
  enough — e.g. the first time we need it without git, or the first audit
  that asks for evidence per criterion?
