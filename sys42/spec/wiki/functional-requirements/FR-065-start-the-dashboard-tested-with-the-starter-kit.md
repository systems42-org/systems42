---
id: FR-065
type: functional-requirement
title: Start the dashboard tested with the Starter Kit
status: draft
created: 2026-12-18
updated: 2026-12-18
sources: ["[[SRC-055-starter-kit-releases-installation-and-platform-support]]"]
related: ["[[DR-050-build-one-manifest-backed-starter-kit-per-release]]", "[[FR-064-update-an-installed-starter-kit]]"]
tags: [functional-requirement]
stereotype: agile
level: story
parent: ["[[FR-010-requirements-dashboard]]"]
building-blocks: ["[[BB-001-dashboard]]", "[[BB-008-starter-kit-release-builder-and-installer]]"]
priority: Must
lane: display
order:
goal: []
delivery:
delivery-checked:
---

# Start the dashboard tested with the Starter Kit

## Story

> follows [[user-story-format]]

As a [[STK-002-requirements-engineers|requirements engineer]] I want **to open my wiki in the dashboard tested with my Starter Kit**, so that **I can browse the installed wiki**.

**Acceptance criteria.** > follows [[acceptance-criteria]]

- Given an installed release and the documented prerequisites, when I start the dashboard using the platform’s documented workflow, then the tested dashboard version opens the installed wiki in a browser.
- Given a different dashboard version, when I select it explicitly, then startup uses that override. A dashboard-only update does not replace the tested default.
- The release verifies the documented Windows PowerShell workflow with Docker Desktop. See [[DR-050-build-one-manifest-backed-starter-kit-per-release]] for how the kit selects and packages the tested version.

## Hierarchy

- **Parent:** [[FR-010-requirements-dashboard]].

> [!note] Open points
> None.
