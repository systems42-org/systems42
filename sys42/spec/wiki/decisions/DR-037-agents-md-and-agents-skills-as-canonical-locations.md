---
id: DR-037
type: decision-record
title: "The schema lives in AGENTS.md and skills in .agents/skills; Claude Code reaches both through an import and symlinks"
status: review
created: 2026-10-24
updated: 2026-12-18
sources: ["[[SRC-055-starter-kit-releases-installation-and-platform-support]]"]
related: ["[[QR-002-harness-independence]]", "[[ISS-007-pass-thresholds-for-model-and-harness-independence]]", "[[DR-031-product-export-via-allow-list-script]]", "[[DR-034-decisions-as-madr-records-in-the-wiki]]"]
tags: [decision-record]
aliases: []
kind: architecture
decided: 2026-10-24
decision-makers: [Peter Gerstbach]
consulted: []
informed: []
drivers: ["[[FR-060-install-systems42-from-a-source-checkout]]", "[[QR-011-install-and-bootstrap-on-windows-macos-and-linux]]"]
amends: ["[[DR-031-product-export-via-allow-list-script]]"]
superseded-by: []
---

# The schema lives in AGENTS.md and skills in .agents/skills; Claude Code reaches both through an import and symlinks

> follows [[MADR]]
>
> The [December 18 amendment](#amendment-2026-12-18-generated-claude-code-skills) replaces the original symlink choice.
>
> Code paths on this page refer to the dashboard app in [systems42-dashboard](https://github.com/systems42-org/systems42-dashboard); meta no longer holds the dashboard code ([#38](https://github.com/systems42-org/systems42/issues/38)).

## Context and Problem Statement

The repository had grown two skill folders with two origins. `.claude/skills/`
held the skills written for this wiki (`capture`, `grill-requirements`,
`new-project`, `requirements-wiki`); `.agents/skills/` held the grilling skills
vendored from mattpocock/skills (`grilling`, `grill-me`, `grill-with-docs`),
with Codex metadata in `agents/openai.yaml`. Each harness reads only some of
these folders, so every harness missed part of the catalogue:

- Claude Code reads only `.claude/skills/`. The `grilling` skill that closes
  every capture was invisible to it; `_system/log.md` records two captures that
  closed without it (2026-10-17).
- `new-project.sh` shipped `.claude/skills/` but not `.agents/skills/`, so every
  spawned project lacked `grilling` (the isaqb-atrium harvest, 2026-10-17).
- The skill contract test accepted a skill found in *either* folder, so it
  checked existence, not discoverability, and passed throughout.
- `grill-with-docs` called a `domain-modeling` skill that was never vendored.

The schema itself was `CLAUDE.md`, which only Claude Code reads by that name.
[[QR-002-harness-independence|QR-002]] asks that Systems42 run in Claude Code,
GitHub Copilot, Codex, AGY and OpenCode with no change beyond harness-specific
configuration. The question: where do the schema and the skills live so that
every harness finds them, with Claude Code still the primary, tested one?

## Decision Drivers

- [[QR-002-harness-independence|QR-002]]: one copy of the method, readable by
  all five named harnesses.
- Claude Code stays the primary harness and must keep working on every version
  a workshop participant might run.
- One authored copy of each file: two copies drift, as the two skill folders
  did.
- `git clone` stays the whole install (no generator step to forget).

## Considered Options

1. **Claude locations canonical**: skills in `.claude/skills/`, `.agents/skills`
   a symlink to it, `AGENTS.md` a symlink to `CLAUDE.md`.
2. **Open-convention locations canonical**: skills in `.agents/skills/`, one
   symlink per skill in `.claude/skills/`; `AGENTS.md` is the schema and
   `CLAUDE.md` the one line `@AGENTS.md`.
3. **`AGENTS.md` only**: drop `CLAUDE.md` and rely on Claude Code reading
   `AGENTS.md` when no `CLAUDE.md` exists.
4. **Generated copies**: one source folder, a `make skills` step that copies it
   into each harness's folder.

## Decision Outcome

Chosen option: **2, open-convention locations canonical**, because the
locations that most harnesses read natively hold the only copy, and Claude Code,
the one harness that reads neither, gets there through mechanisms its
documentation names: a `CLAUDE.md` that imports `AGENTS.md`, and a skill entry
in `.claude/skills/` that is a symlink to a directory elsewhere.

What each harness reads, as checked on 2026-10-24:

| Harness | Skills | Instructions |
|---|---|---|
| OpenCode | `.opencode/skills`, `.claude/skills`, `.agents/skills` | `AGENTS.md` before `CLAUDE.md`; no `@` imports |
| Codex | `.agents/skills` | `AGENTS.md` |
| GitHub Copilot | `.github/skills`, `.claude/skills`, `.agents/skills` | `AGENTS.md` |
| Claude Code | `.claude/skills` only; a symlinked entry loads once | `CLAUDE.md`; `AGENTS.md` only when no `CLAUDE.md` exists, from v2.1.277 |
| AGY (Antigravity) | not settled: Google's codelab says `.agent/skills`, the managed-agents docs `.agents/skills` | not settled |

Concretely:

- `AGENTS.md` is the schema. `CLAUDE.md` contains only `@AGENTS.md`, so Claude
  Code reads the schema on every version and reads it once.
- Every skill lives in `.agents/skills/<name>/`. `.claude/skills/<name>` is a
  relative symlink `../../.agents/skills/<name>`. A new skill gets both.
- The catalogue holds only Systems42's own skills: `capture`,
  `grill-requirements`, `new-project`, `requirements-wiki`. The three vendored
  skills are removed. `grilling` was never once invoked in this repository's
  Claude Code sessions, and every capture closed its round in plain chat; its
  round format (numbered questions, each with a recommended answer, dependent
  questions held for the next round) is now written into `capture.md` step 6 in
  our own words. `grill-me` only started `grilling`. `grill-with-docs` called a
  `domain-modeling` skill that was never vendored, and `grill-requirements`
  replaces it. Anyone who wants the originals installs them in their personal
  skills folder; nothing in Systems42 depends on them.
- Skill and workflow wording names no Claude Code tool ("call the Skill tool");
  `$ARGUMENTS` is named as Claude Code's form of the user's argument.
  Claude-only frontmatter (`argument-hint`) stays: other harnesses ignore
  unknown fields.
- This amends [[DR-031-product-export-via-allow-list-script|DR-031]]'s
  allow-list: `AGENTS.md` joins the product files, `.agents/skills/` the merged
  directories beside `.claude/skills/`. `sync` replaces a project's old real
  skill folders in `.claude/skills/` with the links.

### Consequences

- Good: one copy of every skill and of the schema; OpenCode, Codex and Copilot
  find all of it without configuration; the closing round no longer depends on
  a skill that a harness might not find.
- Good: the contract test now checks discoverability per harness, so the
  failure that hid `grilling` would break the build instead.
- Good: no third-party files to keep current or attribute.
- Bad: OpenCode reads both `.agents/skills` and `.claude/skills`, sees every
  skill twice and logs `WARN duplicate skill name`. Both paths are the same
  file, so it loads one, and nothing changes in behaviour (tested with
  OpenCode 1.18.29).
- Bad: on Windows with `core.symlinks=false`, git checks the links out as small
  text files and Claude Code finds no skills. Workshop machines on Windows need
  symlinks enabled, or the generated copies of option 4 as a fallback.
- Bad: project-specific overrides of the schema (atrium's German titles) still
  have no home that survives `sync`. `CLAUDE.md` can carry Claude-only additions
  below the import; there is no equivalent for the other harnesses yet.
- Neutral: AGY is not supported until its skill path is known; no guessed
  `.agent/skills` link is shipped.

### Confirmation

- `tests/test_skill_contract.py`: every skill named in
  `AGENTS.md`, the workflows or another skill exists in `.agents/skills/`; every
  skill there has a `.claude/skills` link that resolves to it, and no link
  dangles; names follow the Agent Skills rule and match their directory; each
  skill has a description; `CLAUDE.md` imports `@AGENTS.md`.
- `_system/scripts/test-new-project.sh`: `new` ships `AGENTS.md`,
  `.agents/skills/` and the links; `sync` refreshes them and turns an old real
  skill folder into its link; `harvest` carries skills a project added in
  either folder, carries a skill edit once (through `.agents/skills/`, never
  through its link), brings a new skill's link over as a symlink, and the patch
  applies.
- The reference capture run in each harness, per
  [[QR-002-harness-independence|QR-002]], once
  [[ISS-007-pass-thresholds-for-model-and-harness-independence|ISS-007]] sets
  how many must pass.

## Pros and Cons of the Options

**1. Claude locations canonical.** Good: no change for Claude Code users.
Bad: the only copy sits in a vendor-named folder; Codex reaches it only through
a link, and `AGENTS.md` as a symlink to `CLAUDE.md` makes the vendor file the
standard's source.

**2. Open-convention locations canonical.** Good: three of the four harnesses
with a known path read the only copy natively; Claude Code's access uses
documented mechanisms. Bad: OpenCode's duplicate warning; Windows symlinks.

**3. `AGENTS.md` only.** Good: no `CLAUDE.md` at all. Bad: Claude Code reads
`AGENTS.md` only from v2.1.277, not in its first session after an upgrade from
an older version, and not in some Bedrock or no-telemetry sessions before
v2.1.281; it also leaves the skill question open.

**4. Generated copies.** Good: works without symlinks, on any file system.
Bad: copies drift the moment someone edits the wrong one, and a forgotten
generator step breaks `git clone` as the whole install.

## More Information

- Claude Code: skills (code.claude.com/docs/en/skills) and memory, section
  "AGENTS.md" (code.claude.com/docs/en/memory).
- OpenCode: skills and rules (opencode.ai/docs/skills, opencode.ai/docs/rules).
- GitHub Copilot: agent skills (docs.github.com/en/copilot/concepts/customizations/agent-skills).
- ID note: DR-035 and DR-036 are taken on unmerged branches
  (`arc42-metamodel`), so this record is DR-037.

## Amendment (2026-12-11, the schema moves into `sys42/method/`)

[[DR-049-systems42-lives-in-one-visible-sys42-folder-with-method-spec|DR-049]] moves the schema to `sys42/method/AGENTS.md`. The root `AGENTS.md` now
belongs to the repository Systems42 is installed into; Systems42 keeps only a
marked block in it (`<!-- sys42:begin -->` … `<!-- sys42:end -->`) that
points to the schema, and a sync renews only that block. `CLAUDE.md` still
imports the root `AGENTS.md`. Skills stay in `.agents/skills/` with links in
`.claude/skills/`.

## Amendment (2026-12-18, generated Claude Code skills)

Keep `.agents/skills/` as the sole authoring location. For Claude Code, use option 4: generate regular files in `.claude/skills/` in both the checkout and the packaged release. Requiring symlinks prevents skill discovery in a fresh Windows clone without symlink privileges ([[FR-060-install-systems42-from-a-source-checkout]]). Generated files make that checkout work without a manual generation step. CI checks the copies against their sources so they do not drift. The later [[FR-064-update-an-installed-starter-kit|kit update]] must account for projects with older managed symlinks.

This changes only the skill adapters described in [[DR-049-systems42-lives-in-one-visible-sys42-folder-with-method-spec|DR-049]]. The canonical schema location and the `CLAUDE.md` import stay in place.
