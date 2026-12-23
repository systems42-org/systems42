---
id: SRC-060
type: source
title: "delivery.py marks a requirement outdated when only a link's folder changed"
status: captured
created: 2026-12-23
updated: 2026-12-23
tags: [source]
source-type: ticket
origin: archive/captured/delivery-check-ignores-a-moved-folder.md
captured: 2026-12-23
sha256: 26e46ccb9b032c96ef5d64459ca0ae534d70892556e01de2966766e3e98eb880
captured-pages: ["[[FR-032-detect-requirement-drift]]", "[[DT-023-implementation-baseline]]"]
---

# delivery.py marks a requirement outdated when only a link's folder changed

GitHub issue [systems42#241](https://github.com/systems42-org/systems42/issues/241): the drift check marks a delivered requirement `outdated` although only the folder in a link changed.

## Decisions in the opening round

- The exception covers every link whose target lies inside `sys42/spec/`: relative Markdown links and wikilinks that contain a path. The issue names only links to wiki pages and source records. A file name must not be used twice in the vault, which is also an Obsidian rule, so the name identifies the target. Links that leave `sys42/spec/` still count with their full path.
- A page that is `outdated` although its content matches the baseline is reported, not restored. A human confirms the earlier delivery value.
- `sys42/method/migrations/README.md` stays as it is. The changelog says that nothing is left to confirm when `delivery.py` reports `OK` for a page the migration lists.

## Closing round

1. **An `outdated` page that matches its baseline.** The check reports it as an open point, so the run does not count as clean until a human has decided. This also holds for a page a human set to `outdated` on purpose.
2. **A requirement page that itself moves.** Its links are treated the same way: a link that still names the same file is no drift.
