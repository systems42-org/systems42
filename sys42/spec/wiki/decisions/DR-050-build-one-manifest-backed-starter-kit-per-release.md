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
drivers: ["[[FR-050-install-systems42-into-a-repository]]", "[[FR-064-update-an-installed-starter-kit]]", "[[QR-011-install-and-bootstrap-on-windows-macos-and-linux]]", "[[FR-065-start-the-dashboard-tested-with-the-starter-kit]]"]
amends: ["[[DR-031-product-export-via-allow-list-script]]"]
superseded-by: []
---

# Build one manifest-backed Starter Kit per release

> follows [[MADR]]

## Context and Problem Statement

The four installation paths need one release payload. A project may already contain files outside Systems42's ownership. An upgrade needs a baseline to distinguish local edits from the installed release.

The dashboard reads the metamodel, so the release also needs to select the dashboard tested with it.

## Considered Options

1. Keep the checkout export as the distribution format and implement additional routes around it.
2. Build one tagged release with a manifest and one installer shared by the routes.

For the dashboard, the kit supplies the tested initial version because it ships the metamodel that the dashboard reads. Dashboard updates can move independently to a newer compatible release.

## Decision Outcome

Use the second option. Build the versioned ZIP in GitHub Actions from explicit package inputs and the same assembly logic used by a standard-library Python installer. Publish the installer, ZIP, setup skill, and SHA-256 checksums for the installer and ZIP on GitHub Releases. The terminal, setup skill, and new-project skill share the installer. A harness marketplace may distribute the setup skill. An npm package can follow if there is demand.

The manifest inventories shipped paths and hashes, records ownership and the compatible dashboard release, and provides an installed baseline. Hash only the managed block in a shared file such as `AGENTS.md`. A release's installer-owned payload matches across routes. Project-owned content can differ. Pin LF for shipped text files and check hashes from a Windows clone.

The Systems42 repository runs and tests its own HEAD without pinning a Starter Kit release, so maintainers can try changes in the same session. A development install derives its contents and dashboard pin from the checkout and records its source commit separately from a published release.

### Dashboard binding

The manifest records the tested dashboard release and the installer sets the initial `dashboard_version` in `sys42/sys42.yaml`. The launcher and the documented Windows PowerShell workflow read the configured version at startup. [[FR-065-start-the-dashboard-tested-with-the-starter-kit]] defines startup, explicit overrides and independent dashboard updates. The update command uses compatibility data published for dashboard releases to select the newest stable release that supports the installed metamodel. [[FR-064-update-an-installed-starter-kit]] specifies how kit updates handle overrides.

The dashboard repository publishes the Bash launcher. Release assembly and installs from the corresponding tag use the same verified launcher from the pinned dashboard release. Stop if it cannot be verified. The ZIP already contains it. The Windows workflow uses PowerShell and Docker Desktop to run the pinned Linux container with the project mounted read-only. Document it under `sys42/method/`. Docker Desktop may use WSL 2.

The dependency in code goes from the dashboard to the versioned metamodel contract. The Systems42 method and its checks run without dashboard code. Only release assembly needs both the method and a published dashboard artifact.

- **Dashboard CI** tests fixtures owned by the dashboard repository for each supported metamodel version. Record the exact Systems42 commit each fixture comes from. It can come from an unreleased commit. Testing against Systems42 HEAD provides early feedback and does not gate dashboard releases. Maintainers can test a neighboring dashboard checkout during development.
- **Starter Kit release CI** checks that the candidate dashboard declares support for the metamodel in the kit. It then starts that exact dashboard against the assembled kit and verifies that it renders the wiki. Record immutable identities for the verified artifacts in the kit manifest, such as a container image digest and the launcher checksum. These identities record what was tested with the initial kit configuration. Later dashboard updates can change the configured version without changing the release manifest. If either check fails or the artifact cannot be verified, do not publish the kit.

A metamodel change can land and be tested in development before a compatible dashboard is published. Update the candidate pin when the metamodel needs a different dashboard release. The dashboard repository owns changes to its [product scope](https://github.com/systems42-org/systems42-dashboard/blob/main/sys42/spec/wiki/functional-requirements/FR-029-the-dashboard-as-a-product.md), [portability](https://github.com/systems42-org/systems42-dashboard/blob/main/sys42/spec/wiki/quality-requirements/QR-002-runs-alike-on-linux-and-macos.md) and [pinned startup and update behavior](https://github.com/systems42-org/systems42-dashboard/blob/main/sys42/spec/wiki/functional-requirements/FR-042-start-a-pinned-release-with-one-command.md). Any future Windows launcher belongs there.

### Why it is hard to reverse

Released projects keep the manifest as their baseline for file ownership and local edits. Changing or removing that contract after release would require the updater to read old manifests or migrate existing installs. Guessing ownership could overwrite project edits or leave retired files behind. Changing release assembly would also require revalidating all four routes against the same payload and preserving the dashboard pairing for existing releases.

### Consequences

- One assembly implementation serves all routes and a release's installed files can be verified.
- Release CI must check the actual artifacts and maintain an explicit list of what ships.
- End users use `update` to move to another Starter Kit release. `sync` and `harvest` are maintainer and contributor workflows with separate platform limits. Their use of the installed baseline is deferred to the [[FR-064-update-an-installed-starter-kit|update design]] ([[SRC-055-starter-kit-releases-installation-and-platform-support#Closing round|closing-round decision]]).
