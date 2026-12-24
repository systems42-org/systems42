---
id: DR-053
type: decision-record
title: Ship project-changing metamodel changes as frozen migration steps
status: draft
created: 2026-12-19
updated: 2026-12-24
sources: ["[[SRC-056-frozen-migration-steps-per-metamodel-version]]"]
related: ["[[BB-008-starter-kit-release-builder-and-installer]]", "[[DR-049-systems42-lives-in-one-visible-sys42-folder-with-method-spec]]"]
tags: [decision-record]
aliases: []
kind: architecture
decided: 2026-12-19
decision-makers: []
consulted: []
informed: []
drivers: ["[[FR-066-migrate-project-files-when-the-metamodel-changes]]", "[[FR-064-update-an-installed-starter-kit]]", "[[QR-008-safe-evolution-of-derived-projects]]"]
amends: ["[[DR-050-build-one-manifest-backed-starter-kit-per-release]]"]
superseded-by: []
---

# Ship project-changing metamodel changes as frozen migration steps

> follows [[MADR]]

## Context and Problem Statement

`update` ([[FR-064-update-an-installed-starter-kit|FR-064]]) replaces the files Systems42 owns and never changes the files a project owns. Some method changes have to change those project files: a renamed folder, a moved page type, a renamed field. Without a mechanism, an update into such a release creates the new empty folders and leaves the old ones with their content. Earlier layout moves were handled by one-off scripts such as `migrate-layout.py`, and the chain of those scripts broke when the layout changed.

How does a project-changing method change reach installed projects, and when does `update` apply it?

## Decision Drivers

- No project change is lost silently ([[QR-008-safe-evolution-of-derived-projects|QR-008]]).
- Git keeps each moved file's history.
- `update` also runs headless, from an agent.
- A step written once must still do the same thing years later.

## Considered Options

1. Migration steps keyed to the [[DT-027-metamodel|metamodel]] version, shipped in the kit.
2. Migration steps keyed to the Starter Kit release.
3. Migration steps inside the installer instead of the kit.
4. One-off migration scripts per change, run by hand, as before.

## Decision Outcome

Chosen option: **1**, because the metamodel is what a project-changing change alters, its versions are plainly ordered, and the dashboard already reacts to the same version.

- Every change that has to rebuild project files raises the metamodel version, also when it only moves a type's folder (`folder:` on the type).
- A step is one file, `sys42/method/migrations/<from>-to-<to>.py`, owned by Systems42 and shipped in the kit. It is frozen: it imports nothing from `sys42/method/scripts/`, only the Python standard library.
- A released step normally stays unchanged, and a later step fixes its mistakes, so that all projects take the same path. The released step is corrected only when a later step cannot help: the step stops the update, which resets the project, or it destroys content that a later step cannot restore.
- `update` runs every step between the installed and the target metamodel version in order, from the target kit, before it updates the Systems42 files. [[FR-066-migrate-project-files-when-the-metamodel-changes|FR-066]] specifies the observable behavior: clean working tree, commits, rollback, and what is left to a human. The chain starts at 0.8 and serves projects with an installed manifest.

### Consequences

- Good: a project at any supported version reaches the target in one run, and every step is reviewable as a commit.
- Good: a release with no metamodel change has no step, so most updates stay plain file updates.
- Bad: every project-changing change must raise the metamodel version, and the dashboard must declare support for it.
- Bad: steps stay in the kit for good, and a later step that fixes a mistake raises the metamodel version too.

### Confirmation

Each release that ships a step verifies it on a project installed from the preceding release (FR-066). Unit tests run a fixture step through `update`. Each correction of a released step comes with a test that starts before the step and reproduces the mistake.

## Pros and Cons of the Options

- **Release-keyed steps:** match the unit users install, but release names are not reliably ordered (pre-releases, `dev-<commit>` from a checkout), and most releases would carry an empty step.
- **Steps in the installer:** one file less in the kit, but the installer grows with every step and steps are no longer frozen files of their own.
- **One-off scripts:** no new mechanism, but the chain breaks at each layout change, as it did at 0.8 ([[DR-049-systems42-lives-in-one-visible-sys42-folder-with-method-spec|DR-049]]).

## More Information

Projects older than 0.8 and projects without a manifest are migrated by hand, with `sync` and `migrate-layout.py`.
