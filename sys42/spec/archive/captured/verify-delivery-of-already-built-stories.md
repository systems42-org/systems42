---
title: Verify the delivery of stories that are already built
author: Peter Gerstbach
date: 2026-11-22
origin: Discussion with Claude after the first Recover run on systems42-dashboard 8b98d1a
---

# Verify the delivery of stories that are already built

## The problem

Recover ([[FR-035-recover-requirements-and-architecture-from-existing-code]])
lists **delivery candidates**: features the code shows as built while no story
under them records a delivery state. On systems42-dashboard `8b98d1a` it found
13 such requirements (two stories, eleven features).

Today only Implement sets delivery. But running Implement on something already
implemented does not make much sense: it asks for a plan to approve, a branch
and a build, and there is nothing to build. Its workflow has no lighter path;
"backfill" appears only in the log.

My first idea was that Capture sets the stories to delivered when it captures
the recovery report. That does not hold on its own:

- Recover stops at level 1, at features, on purpose. Delivery is recorded on
  stories, against their acceptance criteria. The report says "this feature
  looks built", not "these criteria of this story hold".
- Most Recover findings are *read*, not *observed*. A read finding is not a
  checked criterion. `delivery-checked` would claim a check that never ran,
  and the drift baseline of `delivery.py` would rest on it.

## The idea: a verify mode of Implement

Implement gets a light **verify mode** that consists only of its check step:

- no plan to approve, no branch for building, nothing built;
- every acceptance criterion of each selected story is checked and recorded
  as pass, fail or not verified, with evidence;
- `delivery` and `delivery-checked` are set where all criteria pass;
- several stories in one run, one PR for review.

Capture calls this mode at the end of capturing a recovery report, for the
report's delivery candidates. To the human it looks like one step: capture the
raw file, and at the end the built stories are delivered. Each criterion has
still been checked, and no second skill duplicates Implement's check.

## Open questions

- Does verify mode need the human's approval before it runs, or only the PR
  review afterwards?
- A feature without stories cannot record delivery. Does Capture write its
  stories first, from the report, or are those features left out?
- What happens to a story where some criteria fail: no delivery, or an Issue?
- Does a verify run go to `main` or through a PR, given that setting delivery
  is not a promotion?

## Touches

[[FR-029-implement-requirements]], `_system/workflows/implement.md`, the
`implement` skill, `_system/workflows/capture.md` step 6,
[[FR-036-recover-a-scope-into-a-recovery-report]] (delivery candidates),
[[ACT-004-implement]], [[ACT-005-recover]].
