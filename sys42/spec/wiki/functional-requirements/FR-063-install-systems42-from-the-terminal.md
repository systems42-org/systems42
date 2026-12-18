---
id: FR-063
type: functional-requirement
title: Install Systems42 from the terminal
status: draft
created: 2026-12-18
updated: 2026-12-18
sources: ["[[SRC-055-starter-kit-releases-installation-and-platform-support]]"]
related: ["[[QR-011-install-and-bootstrap-on-windows-macos-and-linux]]"]
tags: [functional-requirement]
stereotype: agile
level: story
parent: ["[[FR-050-install-systems42-into-a-repository]]"]
building-blocks: ["[[BB-008-starter-kit-release-builder-and-installer]]"]
priority: Must
lane: backbone
order:
goal: []
delivery:
delivery-checked:
---

# Install Systems42 from the terminal

## Story

> follows [[user-story-format]]

As a [[STK-005-development-teams]] development team I want **to install the Starter Kit from the terminal**, so that **we can add Systems42 in an empty repository or alongside our existing code**.

**Acceptance criteria.** > follows [[acceptance-criteria]]

- Given an empty or existing Git repository, when I run the documented installer with a release tag or local release ZIP, then it installs the selected release into that repository.
- Given a successful install and the documented prerequisites, when I invoke Bootstrap, then it can create the first wiki page.

## Hierarchy

- **Parent:** [[FR-050-install-systems42-into-a-repository]].

> [!note] Open points
> None.
