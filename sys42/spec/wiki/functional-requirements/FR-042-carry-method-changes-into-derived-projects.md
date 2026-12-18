---
id: FR-042
type: functional-requirement
title: Carry method changes into derived projects
status: draft
created: 2026-12-01
updated: 2026-12-18
sources: ["[[SRC-042-requirements-for-types-and-templates]]", "[[SRC-055-starter-kit-releases-installation-and-platform-support]]"]
related: ["[[QR-008-safe-evolution-of-derived-projects]]", "[[DT-002-starter-kit]]"]
tags: [functional-requirement]
stereotype: agile
level: story
parent: ["[[FR-040-evolve-the-method]]"]
building-blocks: ["[[BB-004-product-export-and-sync]]"]
priority: Must
lane: backbone
order:
goal: []
---

# Carry method changes into derived projects

## Story

As a [[STK-008-founders-and-maintainers|maintainer]] I want **a method change to reach existing projects**, so that **projects stay current without redoing their work**.

**Acceptance criteria.** > follows [[acceptance-criteria]]

- **Given** a project that changed product files or set its own language, **when** a method change is carried into it, **then** those changes are kept or reported, never silently overwritten.

For a released Starter Kit, the end-user command is named `update`. It moves the Starter Kit to another release and uses the installed manifest as the baseline. It can ship after first installation. The contributor workflows `sync` and `harvest` are separate ([[SRC-055-starter-kit-releases-installation-and-platform-support#Closing round|closing-round decision]]).

- **Given** a project with an installed release, **when** the project upgrades to another release, **then** its pages, project configuration, and custom conventions are preserved. When the user has explicitly overridden the dashboard version, `update` reports the override and keeps it unless the user agrees to reset it to the new release’s tested dashboard version ([[SRC-055-starter-kit-releases-installation-and-platform-support#Closing round|closing-round decision]]).
- **Given** a retired path, **when** the project upgrades, **then** the upgrade removes it only if the previous manifest says Systems42 owned it and its content has not been edited. This includes retired skill adapters.
- **Given** an upgrade command is shipped, **when** the new release is verified, **then** the upgrade from the preceding release passes the preservation and conflict checks.

## Hierarchy

- **Parent:** [[FR-040-evolve-the-method|FR-040]].
