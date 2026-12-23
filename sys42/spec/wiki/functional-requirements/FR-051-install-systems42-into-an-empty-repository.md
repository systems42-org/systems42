---
id: FR-051
type: functional-requirement
title: Install Systems42 into an empty repository
status: draft
created: 2026-12-11
updated: 2026-12-22
sources: ["[[SRC-049-how-systems42-is-delivered-installed-into-a-repository]]", "[[SRC-055-starter-kit-releases-installation-and-platform-support]]", "[[SRC-059-license-what-applies-to-a-project-that-installs-the-starter]]"]
related: ["[[DR-047-systems42-installs-into-a-repository]]"]
tags: [functional-requirement]
stereotype: agile
level: story
parent: ["[[FR-050-install-systems42-into-a-repository]]"]
building-blocks: []
priority: Must
lane: backbone
order:
goal: []
delivery: implemented
delivery-checked: 2026-12-22T21:08:50+01:00
---

# Install Systems42 into an empty repository

## Story

> follows [[user-story-format]], [[INVEST]]

As a [[STK-002-requirements-engineers|requirements engineer]] I want **to install Systems42 into an empty repository**, so that **I can start a living spec before any code exists**.

**Acceptance criteria.** > follows [[acceptance-criteria]]

- A fresh Starter Kit contains the method, an empty spec, project config, Systems42 skills for every supported harness, agent instructions that point to the method, and the licence of the method and its scripts ([[SRC-059-license-what-applies-to-a-project-that-installs-the-starter#Closing round|closing-round decision]]).
- **Given** an empty repository **when** a route installs into it **then** the repository contains that kit.
- **Given** the install has finished **and given** the documented prerequisites are met **when** the requirements engineer starts the Bootstrap loop **then** it runs without further setup.

## Hierarchy

- **Parent:** [[FR-050-install-systems42-into-a-repository|FR-050]].
- **Children:** none.

> [!note] Open points
> None.
