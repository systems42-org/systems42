---
id: SRC-056
type: source
title: Frozen migration steps per metamodel version
status: captured
created: 2026-12-19
updated: 2026-12-19
tags: [source]
source-type: document
origin: raw/captured/migrations-per-version.md
captured: 2026-12-19
sha256: 3791627bb48bc28921666b3d8e8b7650f4a60bfda8c8bbacd7deaf7fecb92e0d
captured-pages: ["[[FR-066-migrate-project-files-when-the-metamodel-changes]]", "[[DR-053-ship-project-changing-metamodel-changes-as-frozen-migration]]", "[[FR-040-evolve-the-method]]", "[[RDM-002-starter-kit-update]]", "[[BB-008-starter-kit-release-builder-and-installer]]", "[[FR-067-checks-report-an-outdated-metamodel-and-nothing-else]]"]
---

# Frozen migration steps per metamodel version

Proposal to migrate projects through frozen steps per metamodel version, run in order by the upgrade, with what the move into `sys42/` showed.

## Decisions in the opening round

- Migration steps hang on the metamodel version, not on the Starter Kit release. A change that moves project files, such as a type's folder, raises the metamodel version; the planned move of `raw/` to `inbox/` and `archive/` (systems42#213) raises it to 0.9 and brings the first step, `0.8-to-0.9`.
- `update` does both in one run: first the migration steps, then the update of the Systems42 files.
- Steps live in the kit under `sys42/method/migrations/`, one frozen file per version step; `update` runs them from the target kit.
- `update` commits only the migration steps, moves before rewrites; the update of the Systems42 files stays uncommitted.
- A failed step resets the project to the commit `update` started from; steps therefore need a clean working tree.
- A step never asks. What needs judgement stays unchanged and is listed in the output and in the step's commit message.
- The chain starts at 0.8 and serves projects with an installed manifest.
- This becomes its own story under FR-040, next to FR-064, and a second target of RDM-002.
- A decision record is needed; the rule on raising the version also goes into `metamodel-version.md`.

## Closing round

1. **Priority of FR-066.** Must: without it, an update into a release that moves project folders breaks every installed project.
2. **Projects older than 0.8 or without a manifest.** No requirement or Issue; they are migrated by hand with `sync` and `migrate-layout.py`.
3. **Checks that know only the current version.** Captured as its own story, FR-067, to build after FR-066 and before the move of `raw/` (systems42#213), in its own pull request. The lint then drops its hints for old names, and their tests.
4. **CI across the chain.** Verifying each step on a project from the preceding release is enough while the chain starts at 0.8.
