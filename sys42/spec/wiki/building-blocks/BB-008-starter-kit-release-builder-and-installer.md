---
id: BB-008
type: building-block
title: Starter Kit release builder and installer
status: draft
created: 2026-12-18
updated: 2026-12-18
sources: ["[[SRC-055-starter-kit-releases-installation-and-platform-support]]"]
related: ["[[DT-002-starter-kit]]", "[[BB-004-product-export-and-sync]]"]
tags: [building-block]
parent: "[[CTX-001-systems42-scope]]"
drivers: ["[[FR-050-install-systems42-into-a-repository]]", "[[FR-051-install-systems42-into-an-empty-repository]]", "[[FR-052-install-systems42-into-an-existing-repository-without-changi]]", "[[FR-064-update-an-installed-starter-kit]]", "[[FR-066-migrate-project-files-when-the-metamodel-changes]]", "[[FR-065-start-the-dashboard-tested-with-the-starter-kit]]", "[[QR-011-install-and-bootstrap-on-windows-macos-and-linux]]"]
decisions: ["[[DR-050-build-one-manifest-backed-starter-kit-per-release]]", "[[DR-053-ship-project-changing-metamodel-changes-as-frozen-migration]]", "[[DR-037-agents-md-and-agents-skills-as-canonical-locations]]"]
uses: ["[[BB-002-metamodel]]"]
location:
state: target
superseded-by:
---

# Starter Kit release builder and installer

> follows [[arc42]] (section 5, black box)

## Purpose / Responsibility

Assemble the versioned Starter Kit and place it in a target repository while respecting project-owned files. The release builder and installer share assembly logic and are planned to take over project creation from [[BB-004-product-export-and-sync]]. The installer uses a tagged payload, a local ZIP, or a checkout.

## Interfaces

- The terminal and installation skills invoke the installer.
- Release CI publishes the ZIP, installer, setup skill, and artifact checksums.
- The installed manifest is the baseline for later upgrades. The launcher and dashboard release come from the dashboard repository.
