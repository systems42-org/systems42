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

As a [[STK-002-requirements-engineers|requirements engineer]] I want **to open my wiki in the configured dashboard and update the dashboard independently**, so that **I can use compatible dashboard releases without upgrading the Starter Kit**.

**Acceptance criteria.** > follows [[acceptance-criteria]]

- Given a fresh Starter Kit install, when I start the dashboard using the documented workflow, then the release-tested version opens the wiki. On later starts, the launcher uses the configured `dashboard_version`, including an explicit override, without checking for updates.
- When I run `dashboard.sh update`, it sets `dashboard_version` to the newest stable dashboard release that declares support for the installed metamodel. It skips newer incompatible releases and does not upgrade the Starter Kit.
- If no compatible release can be verified, `update` reports why and leaves `dashboard_version` unchanged.
- The release verifies the documented Windows PowerShell workflow with Docker Desktop. See [[DR-050-build-one-manifest-backed-starter-kit-per-release]] for how the kit selects and packages the tested version.

## Hierarchy

- **Parent:** [[FR-010-requirements-dashboard]].

> [!note] Open points
> None.
