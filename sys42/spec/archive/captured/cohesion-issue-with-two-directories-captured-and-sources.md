# Cohesion issue with two directories (captured and sources)

GitHub issue https://github.com/systems42-org/systems42/issues/213, opened by gernotstarke on 17 December 2026, copied with its four comments on 18 December 2026.

raw is the "inbox" of our karpathy-wiki,
but we keep two directories in raw that imho should get another location:

sources and captured...

both are more "archive" than "inbox".

I will talk to agents about that, but my human judgement calls for something like "archive" or maybe even wiki/archive to keep the top-level clean.

## Comments

### pgerstbach, 18 December 2026, 13:11 UTC

https://github.com/systems42-org/systems42/issues/213#issuecomment-7841363757

I’d move both directories to `sys42/spec/archive/`. `captured/` would hold the unchanged originals, and `sources/` would hold the `SRC-…` provenance records that link those originals to the wiki pages. That leaves `sys42/spec/raw/` as the inbox for pending sources.

The split predates Systems42. [DR-006](https://github.com/systems42-org/systems42/blob/main/sys42/spec/wiki/decisions/DR-006-provenance-records-location.md) gave provenance records their own folder, and [DR-008](https://github.com/systems42-org/systems42/blob/main/sys42/spec/wiki/decisions/DR-008-raw-inbox-ingested-archive.md) moved processed originals out of the inbox. This keeps both roles and gives them a shared home under `spec/`.

### gernotstarke, 18 December 2026, 14:50 UTC

https://github.com/systems42-org/systems42/issues/213#issuecomment-7843943374

ok,  I go for it.

### pgerstbach, 18 December 2026, 15:07 UTC

https://github.com/systems42-org/systems42/issues/213#issuecomment-7844388479

> both are more "archive" than "inbox".

btw: should we rename "raw" to inbox?

### gernotstarke, 18 December 2026, 15:13 UTC

https://github.com/systems42-org/systems42/issues/213#issuecomment-7844543523

yeah, might be easier to explain to other stakeholders than "raw".  it begins to feel cleaner by the hour :-)
