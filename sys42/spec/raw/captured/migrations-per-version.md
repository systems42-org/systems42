# How Systems42 is delivered: one frozen migration per version

Note from 12 December 2026, written by Claude from a discussion with pgerstbach on 12 December, after moving `meta`, the dashboard and the shop example into the `sys42/` layout. It builds on [delivery-releases-with-a-manifest.md](delivery-releases-with-a-manifest.md), which names "requirements for upgrading" but no mechanism.

## Proposal

Metamodel changes migrate the way database schemas do: one script per version step, written once and never changed after its release.

- **One script per step**, e.g. `0.5→0.6`, `0.6→0.7`, `0.7→0.8` (the move into `sys42/`). The version a project is at is already recorded in its `metamodel-version.md`, the way a database records its schema version.
- **An upgrade runs every pending step in order** and commits after each. A step that only moves files commits before it rewrites them, as `migrate-layout.py` does today, so Git keeps every file's history.
- **A released step is frozen.** It does not import helpers that keep changing (today the migrations import `metamodel.py`); it carries what it needs, so it still does the same thing years later.
- **Each step lists what it leaves to a human**, as `migrate-layout.py` does: some changes need judgement and no script can make them.
- **The checks know only the current version.** For an older project, the lint and sync say "upgrade first" and nothing else. The hints about names from before metamodel 0.5 can go.
- **CI runs the whole chain** on a fixture from each old version, e.g. the shop example at metamodel 0.5.

With releases (the note above), an upgrade installs the new release and runs the steps between the project's version and the release's.

## What 12 December showed

1. **The chain broke at the layout move.** `new-project.sh` had collected `migrate-*` commands over time; the move removed them ([systems42#199](https://github.com/systems42-org/systems42/pull/199)). A project older than 0.7 now needs a second checkout at commit `38a597f`, sync and migrations there, then `migrate-layout.py` here.
2. **A short prompt is the honest test.** A fresh session with "bring this wiki up to date, don't push" moved the shop example from 0.5 to 0.8 ([shop-example#4](https://github.com/systems42-org/shop-example/pull/4)). It found the way through `38a597f` from the script's message, but did by hand what the method should have done: the dashboard start without Docker, old paths in pages and the README, retired skills. Fixed in [systems42#200](https://github.com/systems42-org/systems42/pull/200).
3. **Hints for old versions cost the most review time.** Lint messages for names from before metamodel 0.5 pointed to a command that no longer existed; making them exact took two review rounds and introduced new errors each time ([systems42#201](https://github.com/systems42-org/systems42/pull/201)). With frozen steps, these hints would not exist.
4. **A mapping written out in prose does not converge.** Each review round found one more exception to "`_system/<x>` is now `sys42/method/<x>`". DR-049 now points to the tables in `migrate-layout.py` instead. A frozen step is such a table, in one place.
5. **Decisions stay as written.** Rewriting the paths in older decision records mixed old and new statements; they went back as they were, and DR-049 maps the paths once.
6. **Some steps need judgement:** where a project's own brand folder goes, an About page outside `sys42/`, and in the shop example a `release:` on a use case whose children carry the work. A step lists these; a human decides.

## Open questions

1. Where do the steps live, e.g. `sys42/method/migrations/0.7-to-0.8.py`, and does an installed project need old steps at all, or only the installer?
2. One step per metamodel version, or per release? Today they differ: the layout move came with metamodel 0.8.
3. Do the migrations from before 0.7 (at commit `38a597f`) come back as frozen steps, so that the shop example's way works in one run?
4. Does a step also set the dashboard release, or does the kit release do that (point 2 of the note above)?

## What this needs

- A decision record: metamodel changes ship as frozen migration steps, run in order by the upgrade.
- Requirements for upgrading, together with the note above.
- A test fixture per old version.

## Related

- [DR-049](../wiki/decisions/DR-049-systems42-lives-in-one-visible-sys42-folder-with-method-spec.md), [DR-044](../wiki/decisions/DR-044-types-and-stereotypes-hold-the-rules-templates-hold-only-the-page.md), [DR-031](../wiki/decisions/DR-031-product-export-via-allow-list-script.md)
- [delivery-releases-with-a-manifest.md](delivery-releases-with-a-manifest.md)
