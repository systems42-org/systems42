---
id: FR-061
type: functional-requirement
title: Start Systems42 from a release ZIP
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
delivery: implemented
delivery-checked: 2026-12-19T10:56:11+01:00
---

# Start Systems42 from a release ZIP

## Story

> follows [[user-story-format]]

As a [[STK-010-people-new-to-code|person new to code]] I want **to start from a release ZIP**, so that **I can get a working Starter Kit without running an installer**.

**Acceptance criteria.** > follows [[acceptance-criteria]]

- Given a release ZIP, when I extract it into a new folder, then I get a ready-to-use kit with the contents listed in [[FR-051-install-systems42-into-an-empty-repository]].
- The ZIP instructions show how to initialize Git in the extracted folder for Bootstrap.

## Hierarchy

- **Parent:** [[FR-050-install-systems42-into-a-repository]].

> [!note] Open points
> None.
