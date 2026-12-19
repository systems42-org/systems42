# How Systems42 is delivered: installed into a repository

Note from 10 December 2026, written by Claude from a discussion with pgerstbach on 7 to 10 December, with the folder layout agreed on 10 December. It replaces the question of [meta#157](https://github.com/systems42-org/meta/issues/157) (how to split `meta`). Split on 10 December: releases and the manifest are in [delivery-releases-with-a-manifest.md](delivery-releases-with-a-manifest.md), the commit policy in [delivery-spec-changes-travel-with-the-code.md](delivery-spec-changes-travel-with-the-code.md).

**Proposal.** Systems42 installs into a repository, the way speckit, GSD, OpenSpec and BMAD do. A standalone wiki is an install into an empty repository. A system has one living spec, which may cover several code repositories.

## Context and problem

[meta#157](https://github.com/systems42-org/meta/issues/157) asked whether to move the Starter Kit out of `meta` into its own repository. The discussion there showed that the repository layout follows from a question nobody had settled: how does a user get Systems42, and where does it live?

Today the only answer is a wiki that owns its repository (`new-project.sh new`). Our own loops already assume more:

- The Implement loop ([sys42-implement](../.agents/skills/sys42-implement/SKILL.md)) ends in a PR against code.
- [FR-035](../wiki/functional-requirements/FR-035-recover-requirements-and-architecture-from-existing-code.md) (Recover) starts from an existing codebase.
- [GOAL-004](../wiki/goals/GOAL-004-spec-and-code-in-sync.md) measures spec and code changes in one history.

A wiki that owns its repository cannot deliver any of them unless the code moves into the wiki. systems42-dashboard did that (`_system/apps/dashboard`), but no team will move its code into our folder structure.

pgerstbach introduced Implement and Recover because the tools he used (speckit, GSD, OpenSpec, BMAD) are not "only" living requirements repositories. They install into the repository where the code lives.

**Question:** How is Systems42 delivered, and where does it live in a user's repositories?

## Decision drivers

- Spec and code in one history ([GOAL-004](../wiki/goals/GOAL-004-spec-and-code-in-sync.md)).
- Fast adoption ([GOAL-005](../wiki/goals/GOAL-005-fast-adoption.md)): installing into the repository a team already has is faster than starting a new one.
- Harness independence ([QR-002](../wiki/quality-requirements/QR-002-harness-independence.md)).
- Systems42 is built with Systems42 ([CON-003](../wiki/constraints/CON-003-systems42-is-built-with-systems42.md)), and trying a method change in `meta` stays possible in the same session.
- People who are not developers (business analysts, product owners, workshop participants) can still work with the living spec.

## Proposal

### 1. One way to install, from 1.0

The installer installs into any repository, empty or existing, and upgrades it to another release. There is no separate standalone mode: a wiki without code is an install into an empty repository.

Today's commands are `new` and `sync` in `new-project.sh`. Their names in the installer are open (see [delivery-releases-with-a-manifest.md](delivery-releases-with-a-manifest.md)).

### 2. One living spec per system, not one per repository

A system can span several repositories, for example a frontend, a backend and infrastructure. A living spec that covers the whole system is what sets Systems42 apart from tools that specify one change at a time. It cannot be split by repository.

- The living spec lives in one **home repository**, which may hold code too.
- Its config lists the **code repositories** it covers (e.g. `code-repos:`).
- Implement and Recover work on those repositories when an FR or a building block names one. The agent needs a checkout of each; harnesses already open several repositories in one session.
- A **delivery record stores repository and commit**, not only the commit. This goes into 1.0 even if Implement supports only the home repository at first, because adding it later means migrating every delivery record.

**Two systems that reference each other are a different case.** The dashboard is a system of its own, with its own stakeholders (operators, data protection officers, keyholder) and its own release line (image, wheel, Go binaries, macOS app). It keeps its own spec. References between the two wikis are [meta#47](https://github.com/systems42-org/meta/issues/47).

### 3. Everything in one visible `sys42/` folder: `method/` and `spec/`

Systems42 installs into one folder, `sys42/`, in the root of the repository. Inside it, the installer owns `method/` and the project owns everything else. Outside `sys42/`, Systems42 touches only the skills and a managed block in the project's own `AGENTS.md`, which it never replaces ([meta#142](https://github.com/systems42-org/meta/issues/142) moved project rules into `custom/conventions.md`). The skills already carry the `sys42-` prefix ([meta#192](https://github.com/systems42-org/meta/pull/192)).

**Example: a shop installed into its existing code repository.**

```text
shop/                      the existing code repository
├── AGENTS.md              the project's own, with a managed block
├── CLAUDE.md              imports AGENTS.md (Claude Code only)
├── .agents/skills/
│   ├── sys42-bootstrap/   installed, listed in the manifest
│   ├── sys42-capture/
│   ├── …                  one per loop
│   └── deploy/            the project's own skill, untouched
├── .claude/skills/sys42-* → ../../.agents/skills/sys42-*
├── src/                   the project's code, untouched
├── package.json
└── sys42/                 the Obsidian vault
    ├── sys42.yaml         system name, language, brand, code-repos
    ├── method/            owned by the installer, replaced on upgrade
    │   ├── manifest.json  release, dashboard release, file hashes
    │   ├── AGENTS.md      the schema the managed block points to
    │   ├── CHANGELOG.md   the method's release notes
    │   ├── writing-style.md
    │   ├── anchors/
    │   ├── metamodel/
    │   ├── templates/
    │   ├── scripts/       new-page.py, metamodel-lint.py, …
    │   └── docs/
    ├── spec/              owned by the project: the living spec
    │   ├── index.md
    │   ├── raw/
    │   │   ├── ingested/
    │   │   └── sources/
    │   └── wiki/
    │       ├── domain-terms/
    │       ├── goals/
    │       ├── functional-requirements/
    │       └── …          one folder per type
    ├── custom/            owned by the project: rules and variants
    │   ├── conventions.md
    │   ├── stereotypes/
    │   ├── templates/
    │   └── brand/
    └── .obsidian/         Obsidian's own settings
```

How the installer knows which files are its own: see [delivery-releases-with-a-manifest.md](delivery-releases-with-a-manifest.md).

`sys42.yaml` replaces today's `wiki.yaml` and `dashboard.yaml`. The managed block in `AGENTS.md` points to `sys42/method/AGENTS.md`.

The rule for an upgrade is short: it writes `sys42/method/` and the files outside `sys42/` that the manifest lists, and nothing else. A local change to one of them is detected by its hash and reported, not overwritten ([meta#84](https://github.com/systems42-org/meta/issues/84)).

`custom/` sits next to `spec/`, not inside it, because it adapts the method rather than describing the system.

**In `meta`, `sys42/method/` is the source.** `meta` runs its own HEAD ([delivery-releases-with-a-manifest.md](delivery-releases-with-a-manifest.md)), so the folder the installer owns in a user project is where the method is written in `meta`. A release is built from it.

```text
systems42/                   today's meta, renamed (meta#193)
├── AGENTS.md                managed block, as in any project
├── .agents/skills/sys42-*/  the skills' source
├── sys42/
│   ├── sys42.yaml
│   ├── method/              the method's source
│   ├── spec/                Systems42's own spec (today's wiki/, raw/)
│   └── custom/
├── tests/                   release tests (today's test-new-project.sh)
└── .github/workflows/
    └── release.yml          builds the release and the manifest
```

Maintainer scripts that users do not need (`harvest`, the migrations, the release tests) live outside `sys42/method/`, so they are not shipped. That settles the first cleanup step of [meta#157](https://github.com/systems42-org/meta/issues/157).

**No hidden folders.** Tools hide a folder (`.git`, `.venv`) when people should not read it. The method is meant to be read: anchors, metamodel, templates, writing style. Hidden folders also cost:

- ripgrep and fd skip hidden files by default, so agents and people searching the repository miss the method.
- Obsidian does not index dot folders, so templates and anchors disappear from the vault.
- People new to code ([STK-010](../wiki/stakeholders/STK-010-people-new-to-code.md)) do not see them in Finder or Explorer.

The skills are the exception: harnesses read them only from `.agents/skills/` and `.claude/skills/`.

**`spec`, not `wiki`, for the content.** The folder holds `raw/` and `wiki/`, so `wiki` would name it after one of its parts. "Living spec" is the domain term for the whole ([DT-001](../wiki/domain-terms/DT-001-living-spec.md)). Inside `sys42/`, `spec/` does not collide with the RSpec tests that Ruby projects keep in a root `spec/` folder.

**One folder, not `sys42-method/` and `sys42-spec/` side by side**, for three reasons:

- One entry in the root of someone else's repository, and one path for linters, CI and code coverage to exclude.
- `sys42/` is the Obsidian vault and holds method and spec together. Wikilinks such as `[[MADR]]` resolve to the anchors. With two folders side by side, the vault would have to be the repository root, and Obsidian would index every other Markdown file in the code repository.
- Uninstalling is deleting `sys42/` plus the files the manifest lists outside it.

The cost is one folder level more in every path.

## What other tools do with several repositories

Checked on 8 December 2026. The OpenSpec stores documentation, Speck, meta-router and MonoSpecs could not be fetched from the session, so the BMAD and GSD findings rest on search results, not on their documentation.

| Tool | Several repositories | How |
|---|---|---|
| OpenSpec | Yes, official, beta | "Stores": planning in a repository of its own, with the usual `openspec/` layout, shared by several code repositories. The README: "Cross-repo features — one change, one plan, even when the code lands in three repos". Also "Shared requirements": a platform team owns the specs, product teams read them. Whether `apply` works across repositories is not documented in the README. |
| spec-kit | Not official | One user test ([discussion #1119](https://github.com/github/spec-kit/discussions/1119)): spec-kit installed in a spec repository, four more repositories open in a VS Code workspace. The agent found the right code repository on its own and implemented there, but created a feature branch only in the spec repository. |
| BMAD | Not found | The community project meta-router states that BMAD assumes one project per repository. |
| GSD | Not found | Installs globally or per project. GSD 2 isolates work in worktrees, but does not coordinate repositories. |

Point 2 matches the OpenSpec model. The spec-kit test shows where it breaks without support in the tool: branches and delivery stay in the spec repository. The repository in the delivery record addresses that.

Sources: [OpenSpec README](https://raw.githubusercontent.com/Fission-AI/OpenSpec/main/README.md), [spec-kit discussion #1119](https://github.com/github/spec-kit/discussions/1119), [GSD](https://www.mintlify.com/gsd-build/get-shit-done), [GSD 2](https://github.com/kellenff/gsd-2).

## Open questions

1. **Code repositories without the spec:** does a repository listed in `code-repos:` get anything installed, for example a managed block in its `AGENTS.md` that points to the home repository, or nothing?
2. **Scope of 1.0:** does 1.0 ship installing into an existing repository, or only an install into an empty repository, with the layout already designed for existing ones (the `sys42/` folder, manifest, managed block, repository in delivery records)?
3. **Migration:** how do `meta`, systems42-dashboard and isaqb-atrium move to the new layout? All three have their wiki at the repository root today, and every path in the skills and scripts (`_system/`, `wiki/`, `raw/`) changes. `meta` moves in the same PR that follows its rename to `systems42` ([meta#193](https://github.com/systems42-org/meta/issues/193)), so its paths and links break only once.
4. **Users who are not developers:** how do business analysts and product owners work in a code repository with branch protection? The dashboard and Capture through an agent carry part of it. Is that enough?

## What this needs

- A decision record: Systems42 installs into a repository.
- Requirements for installing, for `code-repos:` and for the repository in delivery records.

## Related

- [meta#157](https://github.com/systems42-org/meta/issues/157): the question this note replaces. To be closed with a pointer to the new issue.
- [meta#193](https://github.com/systems42-org/meta/issues/193): rename `meta` to `systems42`, agreed in a call. The move to the `sys42/` layout follows it in the same PR.
- [meta#191](https://github.com/systems42-org/meta/issues/191) and [meta#192](https://github.com/systems42-org/meta/pull/192): loop procedures in `sys42-` skills, merged on 8 December.
- [meta-directories-reworked.md](meta-directories-reworked.md): Hruschka's definitions of every directory in `meta`, with why each exists, from [meta#179](https://github.com/systems42-org/meta/pull/179). Capture both sources together: the `sys42/` layout should keep what those definitions say each folder is for. The same PR raised the question this note answers (ISS-024 there, never merged): "How do we plan to extract the starter kit from meta?"
