---
id: FR-062
type: functional-requirement
title: Install Systems42 through a setup skill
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
delivery-checked: 2026-12-20T18:17:53+01:00
---

# Install Systems42 through a setup skill

## Story

> follows [[user-story-format]]

As a [[STK-011-power-users|power user]] I want **to install Systems42 through a setup skill**, so that **I can start from my agent in the project I choose**.

**Acceptance criteria.** > follows [[acceptance-criteria]]

- Given Codex or Claude Code, when I add the setup skill in its documented project or user skill location, then the harness can discover and invoke it. This route launches for those two harnesses. OpenCode remains in the general [[QR-002-harness-independence|Starter Kit compatibility checks]] ([[SRC-055-starter-kit-releases-installation-and-platform-support#Closing round|closing-round decision]]).
- Given a target repository, when I run the skill, then it fetches the installer and ZIP from the same GitHub release, using the latest stable release by default or the tag I select. It verifies both SHA-256 checksums before invoking the installer and directs me to Bootstrap after installation.
- Given a missing or mismatched checksum, when I attempt setup, then the skill reports the error and stops before executing the installer or writing to the target repository.

## Hierarchy

- **Parent:** [[FR-050-install-systems42-into-a-repository]].

> [!note] Open points
> None.
