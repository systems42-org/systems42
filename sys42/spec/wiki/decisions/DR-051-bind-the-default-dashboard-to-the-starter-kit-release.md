---
id: DR-051
type: decision-record
title: Bind the default dashboard to the Starter Kit release
status: draft
created: 2026-12-18
updated: 2026-12-18
sources: ["[[SRC-055-starter-kit-releases-installation-and-platform-support]]"]
related: ["[[DR-050-build-one-manifest-backed-starter-kit-per-release]]", "[[FR-042-carry-method-changes-into-derived-projects]]"]
tags: [decision-record]
aliases: []
kind: architecture
decided: 2026-12-18
decision-makers: []
consulted: []
informed: []
drivers: ["[[FR-010-requirements-dashboard]]", "[[FR-050-install-systems42-into-a-repository]]", "[[QR-011-install-and-bootstrap-on-windows-macos-and-linux]]"]
amends: []
superseded-by: []
---

# Bind the default dashboard to the Starter Kit release

> follows [[MADR]]

## Context and Problem Statement

The dashboard reads the metamodel. A launcher that selects the newest dashboard independently can replace the version tested with the installed kit. The dashboard is developed and released in a separate repository.

## Considered Options

1. Let each project update the launcher pin independently by default.
2. Have the Starter Kit select the tested dashboard release and allow an explicit override.

## Decision Outcome

Use the second option. The manifest selects the tested dashboard release. The installer copies it to `dashboard_version` in `sys42/sys42.yaml`. The Bash launcher and documented Windows PowerShell workflow use that field. A dashboard-only update preserves the dashboard version tested with the installed Starter Kit. A different dashboard version requires an explicit override. A Starter Kit release update proposes the new tested dashboard version and keeps a local override unless the user agrees to reset it ([[SRC-055-starter-kit-releases-installation-and-platform-support#Closing round|closing-round decision]]).

The dashboard repository publishes the Bash launcher. Release assembly and installs from the corresponding tagged checkout use the same verified launcher from the pinned dashboard release. Stop if it cannot be verified. The ZIP contains the launcher and needs no separate launcher download.

For Windows launch, verify and document the PowerShell workflow under `sys42/method/`: run the pinned Linux container through Docker Desktop, mount the project read-only, and open the installed wiki in a browser. Docker Desktop may use WSL 2. The Windows workflow does not use the Bash launcher or Gunicorn-based uv mode.

### Consequences

- Test dashboard changes against the Systems42 metamodel at HEAD and allow maintainers to try a neighboring dashboard checkout without publishing a release. Update the candidate pin when the new metamodel requires a different dashboard release.
- The dashboard repository owns changes to its [product scope](https://github.com/systems42-org/systems42-dashboard/blob/main/sys42/spec/wiki/functional-requirements/FR-029-the-dashboard-as-a-product.md), [portability](https://github.com/systems42-org/systems42-dashboard/blob/main/sys42/spec/wiki/quality-requirements/QR-002-runs-alike-on-linux-and-macos.md), and [pinned startup and update](https://github.com/systems42-org/systems42-dashboard/blob/main/sys42/spec/wiki/functional-requirements/FR-042-start-a-pinned-release-with-one-command.md). Any future Windows launcher belongs there.
