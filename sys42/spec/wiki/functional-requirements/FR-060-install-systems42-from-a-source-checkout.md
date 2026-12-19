---
id: FR-060
type: functional-requirement
title: Install Systems42 from a source checkout
status: draft
created: 2026-12-18
updated: 2026-12-18
sources: ["[[SRC-055-starter-kit-releases-installation-and-platform-support]]"]
related: ["[[QR-011-install-and-bootstrap-on-windows-macos-and-linux]]", "[[DR-037-agents-md-and-agents-skills-as-canonical-locations]]"]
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

# Install Systems42 from a source checkout

## Story

> follows [[user-story-format]]

As a [[STK-008-founders-and-maintainers|maintainer]] I want **to create a project from a checkout**, so that **I can use the version I checked out, including unreleased changes**.

**Acceptance criteria.** > follows [[acceptance-criteria]]

- Given a Systems42 checkout, when I run the new-project skill, then it installs from that checkout into the selected project.
- Given a fresh Windows clone without symlink privileges, when I start Claude Code in the checkout, then it discovers and can invoke the new-project skill.

## Hierarchy

- **Parent:** [[FR-050-install-systems42-into-a-repository]].

> [!note] Open points
> None.
