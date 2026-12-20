---
id: DR-055
type: decision-record
title: Systems42 uses semantic versioning, the metamodel counts revisions
status: accepted
created: 2026-12-20
updated: 2026-12-20
sources: ["[[SRC-058-the-starter-kit-version-follows-the-metamodel-version]]"]
related: ["[[DR-050-build-one-manifest-backed-starter-kit-per-release]]", "[[DR-053-ship-project-changing-metamodel-changes-as-frozen-migration]]", "[[RDM-001-first-starter-kit-release]]", "[[DT-002-starter-kit]]", "[[BB-008-starter-kit-release-builder-and-installer]]"]
tags: [decision-record]
aliases: []
kind: architecture
decided: 2026-12-20
decision-makers: [Gernot Starke, Peter Gerstbach]
consulted: []
informed: []
drivers: ["[[FR-064-update-an-installed-starter-kit]]", "[[FR-065-start-the-dashboard-tested-with-the-starter-kit]]", "[[FR-066-migrate-project-files-when-the-metamodel-changes]]"]
amends: []
superseded-by: []
---

# Systems42 uses semantic versioning, the metamodel counts revisions

> follows [[MADR]]

## Context and Problem Statement

Systems42 is released as a Git tag and shipped as the [[DT-002-starter-kit|Starter Kit]] ([[DR-050-build-one-manifest-backed-starter-kit-per-release|DR-050]]). The pre-releases so far are `v0.1.0-rc.1` to `v0.1.0-rc.3`, all at metamodel 0.8. The metamodel has its own version, now 0.9. Migration steps are named after it (`0.8-to-0.9.py`, [[DR-053-ship-project-changing-metamodel-changes-as-frozen-migration|DR-053]]), and a dashboard release lists the metamodel versions it reads. Both numbers look alike: Systems42 `v0.8.0` with metamodel 0.9 suggests the step from 0.8 to 0.9. How are the two versioned?

## Decision Drivers

- A Systems42 version and a metamodel version must not be mistaken for each other.
- The metamodel is the most visible part that breaks a specification and makes projects migrate. A skill change can break a user's work too. The version has to say so either way.
- The maintainers choose when Systems42 reaches 1.0.
- `install` and `update` set the dashboard and run the migration steps ([[FR-064-update-an-installed-starter-kit|FR-064]], [[FR-065-start-the-dashboard-tested-with-the-starter-kit|FR-065]], [[FR-066-migrate-project-files-when-the-metamodel-changes|FR-066]]), so a user does not need to read them off the version.

## Considered Options

1. An independent Systems42 version, with the metamodel version as it is.
2. Systems42 `X.Y.Z` ships metamodel `X.Y`.
3. A calendar version for Systems42, such as `2026.12`.
4. Semantic versioning for Systems42, and a whole number for the metamodel that counts its revisions.
5. One version for both: every release is a metamodel revision.

## Decision Outcome

Chosen option: **4**, because the two numbers cannot be mistaken for each other, and the Systems42 version says what breaks, whatever the cause.

- **The metamodel version is a whole number** that counts revisions, as a database counts its schema versions. It rises whenever a dashboard or a project has to react, additive changes included. Every revision has its migration step, which may be empty. The next revision after 0.8 is 9, and its step is `0.8-to-9`.
- **Systems42 follows [semantic versioning](https://semver.org/).** Major: something breaks for users, such as a metamodel revision that leaves work to a human, or a renamed skill. Minor: new features, an additive metamodel revision among them. Patch: fixes. Before 1.0, minor takes the place of major.
- The release notes name the metamodel version, such as "Systems42 v0.8.0 (metamodel 9)".
- Pre-releases are `vX.Y.Z-rc.N`. The stable release is tagged on the commit of its last release candidate.
- The first stable release is `v0.8.0`, after `v0.8.0-rc.1`. Version 1.0 is planned for early January 2027. The pre-releases `v0.1.0-rc.1` to `v0.1.0-rc.3` keep their tags, and `update` moves a project from them like from any release.

### Consequences

- Good: "metamodel 9" and "Systems42 0.8" cannot be confused, and migration steps read like database migrations.
- Good: a breaking skill change shows in the Systems42 version, not only in the changelog.
- Bad: the version does not tell which dashboard fits. The release notes and `install` do.
- Bad: before the first release, the metamodel version file, the step `0.8-to-0.9`, the docs and the dashboard's list of supported versions change from 0.9 to 9.

### Confirmation

The release notes name the metamodel version. A dashboard release lists the whole number among the versions it supports.

## Pros and Cons of the Options

**Option 1.** Free choice, but below 1.0 every number collides with a metamodel version.

**Option 2.** The version names the metamodel and with it the dashboard. Rejected because a breaking skill change has only the patch number, and 1.0 would force the metamodel to 1.0 as well.

**Option 3.** No collision, but no step to 1.0, and the number says when, not what breaks.

**Option 4.** The numbers look different, and each says one thing: the metamodel number counts revisions, the Systems42 number says what breaks. It works like database migrations, which keep a schema version apart from the application's release. Against it: the renumbering from 0.9 to 9 before the release, and the dashboard fit moves to the release notes.

**Option 5.** Every release, a docs fix too, needs a migration step and a new dashboard release.

## More Information

[[RDM-001-first-starter-kit-release|RDM-001]] holds the release sequence.
