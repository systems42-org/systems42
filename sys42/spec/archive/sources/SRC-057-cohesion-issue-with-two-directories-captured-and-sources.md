---
id: SRC-057
type: source
title: Cohesion issue with two directories (captured and sources)
status: captured
created: 2026-12-19
updated: 2026-12-19
tags: [source]
source-type: ticket
origin: archive/captured/cohesion-issue-with-two-directories-captured-and-sources.md
captured: 2026-12-19
sha256: 4d9ef7a4a5f08d3e385a7a8d1a3afd6c83706546530c8b1f858492802cafc169
captured-pages: ["[[DR-054-the-inbox-holds-pending-sources-the-archive-holds-captured-o]]", "[[DT-038-inbox]]", "[[DT-039-archive]]", "[[RDM-003-inbox-and-archive-layout]]", "[[RDM-001-first-starter-kit-release]]", "[[DT-003-capture]]", "[[DT-029-specification-wiki]]", "[[FR-057-capture-a-source-that-is-not-yet-in-the-inbox]]"]
---

# Cohesion issue with two directories (captured and sources)

GitHub issue [systems42#213](https://github.com/systems42-org/systems42/issues/213) with its four comments: `captured/` and `sources/` leave the inbox for an archive, and `raw/` becomes `inbox/`.

## Decisions in the opening round

- One decision record covers both moves, the archive and the rename to `inbox`.
- The folder for source records keeps its name, `archive/sources/`.
- The capture skill recognises "raw" as a name for the inbox until the second Starter Kit release. The first release ships both words.
- The migration is project work: a roadmap entry that comes before the first Starter Kit release, not a requirement.
- Inbox and Archive become domain terms. Inbox has the alias `raw`.
- The maintainers are responsible for the roadmap entry. It has no date.

Decided by Gernot Starke on 18 December 2026, when planning the change before this capture:

- `raw/assets/` goes: removed when empty, moved to `archive/assets/` and reported when not.
- Links to a source record name the file alone, without a path.
- Both moves ship as one migration step from metamodel 0.8 to 0.9 at `sys42/method/migrations/0.8-to-0.9.py`, a frozen step as [[DR-053-ship-project-changing-metamodel-changes-as-frozen-migration|DR-053]] defines it.
- A dashboard release that reads both layouts comes before the method change.

## Closing round

1. **When the layout moves.** Before the first Starter Kit release. `update` follows with RDM-002, together with FR-066 and FR-067. This changes the order in answer 3 of the closing round of [[SRC-056-frozen-migration-steps-per-metamodel-version|SRC-056]], which put FR-067 before the move. Peter Gerstbach is told in systems42#213.
2. **Who runs the step.** A maintainer, by hand, in each known project. Sync refuses a project still on 0.8 and names the command.
3. **Uncommitted files.** The step stops, as FR-066 asks of `update`. It says to commit or stash, or to move uncommitted inbox files to a folder outside the project until the step is done.
4. **Driver of DR-054.** GOAL-005, fast adoption.
5. **Amendment notes in DR-006, DR-008, DR-049 and DR-024.** They go into the pull request that promotes DR-054 to `accepted`.
6. **"raw inbox" in FR-057.** Changed to "inbox" now. The meaning of the requirement is the same. Its implementation claim comes under the drift check.
7. **ISS-004.** The resolved Issue stays as written. DR-054 states the change.
8. **Reminder for "raw".** A GitHub issue in systems42-org/systems42 names the second Starter Kit release as the time to remove the word from the capture skill.
9. **Dashboard release.** A GitHub issue in systems42-org/systems42-dashboard asks for the release that reads both layouts.
