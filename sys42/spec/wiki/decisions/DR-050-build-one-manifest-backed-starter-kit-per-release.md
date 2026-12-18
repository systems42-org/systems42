---
id: DR-050
type: decision-record
title: Build one manifest-backed Starter Kit per release
status: draft
created: 2026-12-18
updated: 2026-12-18
sources: ["[[SRC-055-starter-kit-releases-installation-and-platform-support]]"]
related: ["[[BB-008-starter-kit-release-builder-and-installer]]"]
tags: [decision-record]
aliases: []
kind: architecture
decided: 2026-12-18
decision-makers: []
consulted: []
informed: []
drivers: ["[[FR-050-install-systems42-into-a-repository]]", "[[FR-042-carry-method-changes-into-derived-projects]]", "[[QR-011-install-and-bootstrap-on-windows-macos-and-linux]]"]
amends: ["[[DR-031-product-export-via-allow-list-script]]"]
superseded-by: []
---

# Build one manifest-backed Starter Kit per release

> follows [[MADR]]

## Context and Problem Statement

The four installation paths need one release payload. A project may already contain files outside Systems42's ownership. An upgrade needs a baseline to distinguish local edits from the installed release.

## Considered Options

1. Keep the checkout export as the distribution format and implement additional routes around it.
2. Build one tagged release with a manifest and one installer shared by the routes.

## Decision Outcome

Use the second option. Build the versioned ZIP in GitHub Actions from explicit package inputs and the same assembly logic used by a standard-library Python installer. Publish the installer, ZIP, setup skill, and SHA-256 checksums for the installer and ZIP on GitHub Releases. The terminal, setup skill, and new-project skill share the installer. A harness marketplace may distribute the setup skill. An npm package can follow if there is demand.

The manifest inventories shipped paths and hashes, records ownership and the compatible dashboard release, and provides an installed baseline. Hash only the managed block in a shared file such as `AGENTS.md`. A release's installer-owned payload matches across routes. Project-owned content can differ. Pin LF for shipped text files and check hashes from a Windows clone.

The Systems42 repository runs and tests its own HEAD without pinning a Starter Kit release, so maintainers can try changes in the same session. A development install derives its contents and dashboard pin from the checkout and records its source commit separately from a published release.

### Consequences

- One assembly implementation serves all routes and a release's installed files can be verified.
- Release CI must check the actual artifacts and maintain an explicit list of what ships.
- End users use `update` to move to another Starter Kit release. `sync` and `harvest` are maintainer and contributor workflows with separate platform limits. Their use of the installed baseline is deferred to the [[FR-042-carry-method-changes-into-derived-projects|update design]] ([[SRC-055-starter-kit-releases-installation-and-platform-support#Closing round|closing-round decision]]).
