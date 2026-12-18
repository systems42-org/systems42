---
id: FR-050
type: functional-requirement
title: Install Systems42 into a repository
status: draft
created: 2026-12-11
updated: 2026-12-18
sources: ["[[SRC-049-how-systems42-is-delivered-installed-into-a-repository]]", "[[SRC-055-starter-kit-releases-installation-and-platform-support]]"]
related: ["[[DR-047-systems42-installs-into-a-repository]]", "[[DR-049-systems42-lives-in-one-visible-sys42-folder-with-method-spec]]", "[[FR-064-update-an-installed-starter-kit]]"]
tags: [functional-requirement]
stereotype: agile
level: feature
parent: []
building-blocks: []
priority: Must
lane: backbone
order:
goal: ["[[GOAL-005-fast-adoption]]", "[[GOAL-004-spec-and-code-in-sync]]"]
delivery:
delivery-checked:
---

# Install Systems42 into a repository

## Story

> follows [[user-story-format]]

As a [[STK-005-development-teams|development team]] I want **to install Systems42 into the repository I work in, empty or existing**, so that **spec and code share one history and I start without moving my code**.

**PROBLEM / GOAL**

A Systems42 wiki owns its repository today. A team with code has to keep its spec elsewhere or move its code into the wiki, so [[FR-029-implement-requirements|Implement]] and [[FR-035-recover-requirements-and-architecture-from-existing-code|Recover]] cannot work where the code lives ([[DR-047-systems42-installs-into-a-repository|DR-047]]).

**Success metric(s).** Time from first contact to the first captured source, target at most 5 minutes ([[GOAL-005-fast-adoption|GOAL-005]]). The install is part of that time. Baseline is not yet measured.

**Scope.** In: first installation into empty or existing repositories, the four launch routes and their distribution, and naming the code repositories a spec covers. Out: updating an installed release ([[FR-064-update-an-installed-starter-kit]]) and harvesting local changes.

All launch routes use the kit contents in [[FR-051-install-systems42-into-an-empty-repository]]. The repository-specific criteria in [[FR-051-install-systems42-into-an-empty-repository]] and [[FR-052-install-systems42-into-an-existing-repository-without-changi]] apply to the relevant target. [[QR-011-install-and-bootstrap-on-windows-macos-and-linux]] defines the launch platform checks.

## Hierarchy

- **Parent:** none.
- **Children:** [[FR-051-install-systems42-into-an-empty-repository|FR-051]] first, then [[FR-052-install-systems42-into-an-existing-repository-without-changi|FR-052]], and [[FR-053-name-the-code-repositories-a-spec-covers|FR-053]].
- **Launch routes:** [[FR-060-install-systems42-from-a-source-checkout]], [[FR-061-start-systems42-from-a-release-zip]], [[FR-062-install-systems42-through-a-setup-skill]], [[FR-063-install-systems42-from-the-terminal]].

> [!note] Open points
> - The success metric's baseline is not yet measured.
