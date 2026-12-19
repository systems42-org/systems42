---
id: SRC-043
type: source
title: Meta repository directory definitions
status: captured
created: 2026-12-05
updated: 2026-12-11
tags: [source]
source-type: document
origin: archive/captured/meta-directories-reworked.md
captured: 2026-12-11
sha256: f47c791c2f5dccf501b175ddae0c4308fd1b8c82b790ace609a416386e13ed88
captured-pages: ["[[DT-001-living-spec]]", "[[DT-029-specification-wiki]]", "[[DT-031-semantic-anchor]]", "[[DT-033-skill]]", "[[DT-034-projection]]", "[[DT-035-page-template]]", "[[DT-036-project-convention]]", "[[DR-049-systems42-lives-in-one-visible-sys42-folder-with-method-spec]]"]
---

# Meta repository directory definitions

Peter Hruschka's definitions of every directory in `meta`, with why each exists and his annotations in German, from [meta#179](https://github.com/systems42-org/systems42/pull/179) (5 December 2026). A first capture on that branch was never merged; this one takes over its term pages and IDs.

## Closing round
- Hruschka's note that `sys42-new-project` should come first is settled by [[DR-047-systems42-installs-into-a-repository]]: the installer is the first step, before Bootstrap.
- [[DT-001-living-spec]] now names [[DT-029-specification-wiki]] as the structure that holds a living spec.

## Decisions in the opening round
- The first capture's pages are taken over under their IDs and brought to the current state. [[DT-029-specification-wiki]], [[DT-031-semantic-anchor]], [[DT-033-skill]], [[DT-034-projection]], [[DT-035-page-template]] and [[DT-036-project-convention]] stay. DT-030 (source layer) and DT-032 (workflow) stay unused: `raw/` and the Source type cover the first, and workflows no longer exist.
- Specification wiki and [[DT-001-living-spec]] are two terms: the structure and the concept it holds.
- [[DT-036-project-convention]] means the rules in the project's conventions file, not every adaptation in `custom/`.
- Only important terms and building blocks become pages. Where each of today's folders goes is decided in the pull request that moves `meta` to the `sys42/` layout, with these settled now:
  - `raw/examples/` is deleted. It has been empty since September.
  - The systems42 brand moves into the method. A project's own brand goes into `custom/brand/`, and `brand/` in `meta` goes once the dashboard reads the method's brand. Its newer `intro.html` goes there first.
  - `docs/superpowers/` stays in `meta` only, outside the method, and is never shipped.
  - The product ships no `Makefile`. The dashboard starter goes to `sys42/dashboard.sh`, owned by the installer. A Windows starter follows with [meta#87](https://github.com/systems42-org/systems42/issues/87). `meta` keeps a maintainer `Makefile`, which absorbs `meta.mk`.
  - `ABOUT-SYSTEMS42.md`, `CHANGELOG.md` and the `migrate-*.py` scripts go to the method.
- [[DR-049-systems42-lives-in-one-visible-sys42-folder-with-method-spec]] records the brand, the dashboard starter, the missing `Makefile` and the maintainer files.
- Checked against the repository: the definitions of `_system/workflows/`, `_templates/`, notations, `docs/req42/`, `docs/superpowers/`, the metamodel rules (Inspect applies them, not the linter) and the Recover skill no longer hold or were wrong. The pages above state the current facts.
