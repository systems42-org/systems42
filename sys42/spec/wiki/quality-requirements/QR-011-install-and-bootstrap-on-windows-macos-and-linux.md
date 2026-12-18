---
id: QR-011
type: quality-requirement
title: Install and bootstrap on Windows, macOS and Linux
status: draft
created: 2026-12-18
updated: 2026-12-18
sources: ["[[SRC-055-starter-kit-releases-installation-and-platform-support]]"]
related: ["[[FR-050-install-systems42-into-a-repository]]", "[[DR-051-bind-the-default-dashboard-to-the-starter-kit-release]]", "[[QR-002-harness-independence]]"]
tags: [quality-requirement]
dimensions: [flexible, operable]
priority: must
testable: true
---

# Install and bootstrap on Windows, macOS and Linux

**Q42 dimensions.** Flexible and operable.

**Scenario (Q42 quality scenario).** > follows [[Q42]]

- **Source.** A team or individual adopting Systems42.
- **Stimulus.** Uses any of the four installation routes and starts Bootstrap.
- **Environment.** Windows, macOS, or Linux, with the documented prerequisites for the route. Windows installation and Bootstrap use native tools without WSL, Bash, or symlink privileges.
- **Response.** The kit is installed and Bootstrap can create its first wiki page. Shipped skills that run Python scripts use the documented Python interpreter for the platform.
- **Measure.** All four routes pass on all three platforms for each release. Automate ZIP extraction, empty and existing repository installation, conflict checks, checksum failures, manifest checks, and first-page creation. Smoke-test skill discovery and invocation in the supported launch harnesses. Verify the Windows dashboard start separately under [[DR-051-bind-the-default-dashboard-to-the-starter-kit-release]], with its documented Docker prerequisites.

**Applies to.** [[FR-050-install-systems42-into-a-repository]]. Document Git, the supported Python version, PyYAML where needed, and the harness prerequisites before installation.
