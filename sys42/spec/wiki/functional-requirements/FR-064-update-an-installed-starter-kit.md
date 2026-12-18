---
id: FR-064
type: functional-requirement
title: Update an installed Starter Kit
status: draft
created: 2026-12-18
updated: 2026-12-18
sources: ["[[SRC-055-starter-kit-releases-installation-and-platform-support]]"]
related: ["[[FR-042-carry-method-changes-into-derived-projects]]", "[[QR-008-safe-evolution-of-derived-projects]]", "[[DR-050-build-one-manifest-backed-starter-kit-per-release]]", "[[DR-051-bind-the-default-dashboard-to-the-starter-kit-release]]"]
tags: [functional-requirement]
stereotype: agile
level: story
parent: ["[[FR-040-evolve-the-method]]"]
building-blocks: ["[[BB-008-starter-kit-release-builder-and-installer]]"]
priority: Must
lane: backbone
order:
goal: []
delivery:
delivery-checked:
---

# Update an installed Starter Kit

## Story

> follows [[user-story-format]]

As a [[STK-005-development-teams|development team]] I want **to move our installed Starter Kit to another release with `update`**, so that **we can keep the method current without losing project work**.

**Acceptance criteria.** > follows [[acceptance-criteria]]

- Given an installed kit and a target release, when I run `update`, then it uses the installed manifest as the baseline, preserves the project spec, config and custom conventions, and reports conflicts in managed files and leaves those files untouched.
- Given a local dashboard version override, when I update the kit, then the command keeps the override unless I agree to reset it to the target release’s tested dashboard version ([[SRC-055-starter-kit-releases-installation-and-platform-support#Closing round|closing-round decision]]).
- Given a path retired in the target release, when I update the kit, then the command removes it only if the installed manifest lists it as Systems42-owned and it is unedited.
- Each release offering `update` verifies the preservation and conflict behavior when updating from its preceding release.

`update` can ship after first installation.

## Hierarchy

- **Parent:** [[FR-040-evolve-the-method]].

> [!note] Open points
> None.
