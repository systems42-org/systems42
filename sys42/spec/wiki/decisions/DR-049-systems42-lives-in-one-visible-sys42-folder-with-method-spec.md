---
id: DR-049
type: decision-record
title: Systems42 lives in one visible sys42 folder with method, spec and custom
status: accepted
created: 2026-12-11
updated: 2026-12-19
sources: ["[[SRC-049-how-systems42-is-delivered-installed-into-a-repository]]", "[[SRC-043-meta-directory-definitions]]"]
related: ["[[DT-029-specification-wiki]]", "[[DR-047-systems42-installs-into-a-repository]]", "[[DR-048-one-living-spec-per-system-in-a-home-repository]]", "[[FR-052-install-systems42-into-an-existing-repository-without-changi]]", "[[FR-046-apply-project-specific-conventions]]"]
tags: [decision-record]
aliases: []
kind: architecture
decided: 2026-12-11
decision-makers: [Peter Gerstbach, Gernot Starke]
consulted: [Peter Hruschka]
informed: []
drivers: ["[[QR-002-harness-independence]]", "[[FR-052-install-systems42-into-an-existing-repository-without-changi]]"]
amends: ["[[DR-037-agents-md-and-agents-skills-as-canonical-locations]]", "[[DR-028-systems42-built-with-itself]]", "[[DR-008-raw-inbox-ingested-archive]]", "[[DR-031-product-export-via-allow-list-script]]"]
superseded-by: []
---

# Systems42 lives in one visible sys42 folder with method, spec and custom

> The references to skill symlinks below describe the original layout. See [[DR-037-agents-md-and-agents-skills-as-canonical-locations#Amendment (2026-12-18, generated Claude Code skills)|DR-037]] for the planned switch to generated files.

> follows [[MADR]]

> Amended by [[DR-054-the-inbox-holds-pending-sources-the-archive-holds-captured-o|DR-054]]
> (2026-12-19): `spec/` holds `inbox/`,
> `archive/` and `wiki/`.

## Context and Problem Statement

Systems42 installs into a repository that may already hold code ([[DR-047-systems42-installs-into-a-repository|DR-047]]). Today the method and the spec spread over the repository root: `_system/`, `wiki/`, `raw/`, `custom/`, `docs/`, `AGENTS.md`. In someone else's repository that collides with their files, and an upgrade cannot tell its files from the project's. Where do the method and the spec go?

## Decision Drivers

- An install leaves the repository's own files alone ([[FR-052-install-systems42-into-an-existing-repository-without-changi|FR-052]]).
- The method is meant to be read: anchors, metamodel, templates, writing style. [[STK-010-people-new-to-code|People new to code]] find it in Finder or Explorer.
- Harnesses read skills only from `.agents/skills/` and `.claude/skills/` ([[QR-002-harness-independence|QR-002]]).
- Obsidian opens one folder as a vault, and wikilinks such as `[[MADR]]` must resolve to the anchors.

## Considered Options

1. **Everything in the repository root**, as today.
2. **One hidden folder**, such as `.sys42/`.
3. **Two visible folders side by side**, `sys42-method/` and `sys42-spec/`.
4. **One visible folder `sys42/`** with `method/`, `spec/` and `custom/`.

## Decision Outcome

Chosen option: **4, one visible `sys42/` folder**, because it is one entry in a foreign root, one path for linters, CI and coverage to exclude, and one Obsidian vault that holds method and spec together.

```text
sys42/                 the Obsidian vault
├── dashboard.sh       starts the dashboard, owned by the installer
├── sys42.yaml         system name, language, brand, code-repos
├── method/            owned by the installer, replaced on upgrade
├── spec/              owned by the project: the living spec
│   ├── index.md
│   ├── raw/
│   │   └── captured/
│   └── wiki/
├── custom/            owned by the project: rules and variants
└── .obsidian/
```

- The installer owns `sys42/method/`: schema (`AGENTS.md`), changelog, license notice, writing style, anchors, metamodel, templates, scripts including the migrations, docs, and the systems42 brand. It also owns the dashboard starter `sys42/dashboard.sh`, which sits outside `method/` so people find and type it. The project owns everything else in `sys42/`.
- A project with a brand of its own puts it in `custom/brand/`. Without one, the dashboard shows the brand in `method/`.
- `sys42.yaml` replaces `_system/wiki.yaml`. `dashboard.yaml` is dropped: the dashboard keeps hidden sections only for the session.
- Earlier decisions name the old layout and stay as written: `_system/<x>` is now `sys42/method/<x>`, except `_system/wiki.yaml`, now `sys42/sys42.yaml`, and `_system/index.md`, now `sys42/spec/index.md`; the top-level `wiki/` and `raw/` sit in `sys42/spec/`. `_system/workflows/`, `_system/log.md` and `_system/dashboard.yaml` are gone (skills, the Git history and the dashboard session replace them), and `_system/adr/` became `sys42/spec/wiki/decisions/` ([[DR-034-decisions-as-madr-records-in-the-wiki|DR-034]]). The full list of where each old path went is in `sys42/method/scripts/migrate-layout.py` (`MOVES`, `METHOD_SOURCE_MOVES`, `DROPPED`).
- Paths in `sys42.yaml`, such as `brand:` and `about:`, are relative to `sys42/`, and the dashboard reads nothing outside `sys42/`. A project's brand folder and About page live in `sys42/custom/`.
- Systems42 ships no `Makefile`: one in the root collides with a code repository's own and needs Make, which Windows lacks.
- Outside `sys42/`, Systems42 writes only its `sys42-` skills in `.agents/skills/` with their links in `.claude/skills/`, and a managed block in the project's `AGENTS.md` that points to `sys42/method/AGENTS.md`. It never replaces the project's `AGENTS.md`.
- `spec`, not `wiki`, names the folder that holds `raw/` and `wiki/`, after the [[DT-001-living-spec|living spec]]. Inside `sys42/` it does not collide with a root `spec/` of RSpec tests.
- `raw/captured/` replaces `raw/ingested/` for sources that have been captured, after the loop's name.
- `custom/` sits next to `spec/` because it adapts the method ([[FR-046-apply-project-specific-conventions|FR-046]]) rather than describing the system.
- In `meta`, `sys42/method/` is the method's source and `sys42/spec/` is Systems42's own living spec. Maintainer files that users do not need, such as the release tests, the maintainer `Makefile` and the design notes, live in `maintainer/` and the root, outside `sys42/method/`, and are never shipped. `harvest` stays in `new-project.sh` until the installer ([[FR-051-install-systems42-into-an-empty-repository|FR-051]]) replaces it.

### Consequences

- Good: uninstalling is deleting `sys42/` plus the skills and the managed block.
- Bad: the installer owns one file outside `method/`, the dashboard starter, so ownership is not one folder alone. An upgrade finds it through the list of installed files.
- Good: ripgrep, fd and Obsidian index the method, which they skip in hidden folders.
- Bad: every path gets one folder level more, and every path in skills, scripts and pages changes once.
- Amends [[DR-037-agents-md-and-agents-skills-as-canonical-locations|DR-037]]: the schema moves from the root `AGENTS.md` to `sys42/method/AGENTS.md`, and the root `AGENTS.md` belongs to the project. Skills stay in `.agents/skills/` with links in `.claude/skills/`.
- Amends [[DR-008-raw-inbox-ingested-archive|DR-008]]: captured sources move to `raw/captured/` instead of `raw/ingested/`.
- Amends [[DR-028-systems42-built-with-itself|DR-028]]: product and project content stay in one repository, separated by `sys42/method/` and `sys42/spec/`.
- Amends [[DR-031-product-export-via-allow-list-script|DR-031]]: the allow-list becomes one mirrored folder, `sys42/method/`, the merged skill and vault folders, and three single files: `CLAUDE.md` and the READMEs in `sys42/custom/stereotypes/` and `sys42/custom/templates/`.
