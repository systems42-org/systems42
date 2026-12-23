# delivery.py marks a requirement outdated when only a link's folder changed

GitHub issue https://github.com/systems42-org/systems42/issues/241, opened by gernotstarke on 20 December 2026, copied on 23 December 2026. It had no comments.

**Found** while moving systems42-dashboard to metamodel 0.9 ([systems42-dashboard#310](https://github.com/systems42-org/systems42-dashboard/pull/310)).

**What happens.** The step `0.8-to-0.9` rewrites relative Markdown links to source records. `delivery.py` compares the page text as it is, so it marks every implemented requirement with such a link as `outdated`, although the link still leads to the same record. In the dashboard wiki this hit FR-075. The whole difference was, twice:

```diff
-[closing round 1](../../raw/sources/SRC-063-the-dashboard-follows-the-project-language.md#closing-round)
+[closing round 1](../../archive/sources/SRC-063-the-dashboard-follows-the-project-language.md#closing-round)
```

A human then has to confirm by hand that nothing functional changed. Any project that migrates with such links gets the same false alarm, and the migration announces it in its "To decide" list.

**Proposal.** `inspect_page` in `sys42/method/scripts/delivery.py` compares relative links to wiki pages and source records by file name and anchor, without the folder. It already ignores changes made by earlier migrations in a similar way (`migrate-stereotypes`, the roadmap fields).

**Must still count as drift**
- a link that now names another page or another anchor
- a changed link text
- an external link (`https://…`) that changed

**To do**
- Change the comparison, with tests for the cases above.
- The step `0.8-to-0.9` is frozen, so its "To decide" line stays. Decide whether `sys42/method/migrations/README.md` should say that such a line can be ignored when `delivery.py` reports no drift.
