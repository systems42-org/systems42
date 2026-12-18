---
id: FR-052
type: functional-requirement
title: Install Systems42 into an existing repository without changing its files
status: draft
created: 2026-12-11
updated: 2026-12-18
sources: ["[[SRC-049-how-systems42-is-delivered-installed-into-a-repository]]", "[[SRC-055-starter-kit-releases-installation-and-platform-support]]"]
related: ["[[DR-047-systems42-installs-into-a-repository]]", "[[DR-049-systems42-lives-in-one-visible-sys42-folder-with-method-spec]]", "[[FR-049-keep-each-loop-s-procedure-in-one-skill]]"]
tags: [functional-requirement]
stereotype: agile
level: story
parent: ["[[FR-050-install-systems42-into-a-repository]]"]
building-blocks: []
priority: Must
lane: backbone
order:
goal: []
delivery:
delivery-checked:
---

# Install Systems42 into an existing repository without changing its files

## Story

> follows [[user-story-format]], [[INVEST]]

As a [[STK-005-development-teams|development team]] I want **to install Systems42 into our existing code repository without it changing our files**, so that **we can adopt it without a migration and remove it again cleanly**.

**Acceptance criteria.** > follows [[acceptance-criteria]]

These criteria apply to every supported route that installs into an existing repository.

- **Given** a repository with its own files and none that the installer would create **when** the installer has run **then** the repository holds the same install as after an install into an empty repository ([[FR-051-install-systems42-into-an-empty-repository|FR-051]]), and the Bootstrap loop runs without further setup.
- **Given** a repository with its own files **when** the installer runs **then** it writes only into Systems42's own folder, Systems42's own skills and one marked block in the project's agent instructions.
- **Given** the project already has agent instructions **when** the installer runs **then** their text outside the marked block is unchanged.
- **Given** the project has its own skills **when** the installer runs **then** they are unchanged.
- **Given** a file the installer would write already exists and is not the installer's **when** the installer runs **then** it stops before writing anything and names the conflicting path.

## Hierarchy

- **Parent:** [[FR-050-install-systems42-into-a-repository|FR-050]].
- **Children:** none.

> [!note] Open points
> None.
