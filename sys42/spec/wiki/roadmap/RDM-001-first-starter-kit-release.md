---
id: RDM-001
type: roadmap-entry
title: First Starter Kit release
status: draft
created: 2026-12-18
updated: 2026-12-20
sources: ["[[SRC-055-starter-kit-releases-installation-and-platform-support]]", "[[SRC-058-the-starter-kit-version-follows-the-metamodel-version]]"]
related: ["[[DR-050-build-one-manifest-backed-starter-kit-per-release]]", "[[QR-011-install-and-bootstrap-on-windows-macos-and-linux]]", "[[RDM-002-starter-kit-update]]", "[[RDM-003-inbox-and-archive-layout]]", "[[DR-055-systems42-uses-semantic-versioning-the-metamodel-counts-revi]]"]
tags: [roadmap-entry]
kind: release
release-key: "starter-kit-first-release"
target-date:
responsible:
targets:
  - to: "[[FR-060-install-systems42-from-a-source-checkout]]"
  - to: "[[FR-061-start-systems42-from-a-release-zip]]"
  - to: "[[FR-062-install-systems42-through-a-setup-skill]]"
  - to: "[[FR-063-install-systems42-from-the-terminal]]"
  - to: "[[FR-064-update-an-installed-starter-kit]]"
  - to: "[[FR-065-start-the-dashboard-tested-with-the-starter-kit]]"
  - to: "[[FR-066-migrate-project-files-when-the-metamodel-changes]]"
uses: []
---

# First Starter Kit release

**Deliverable.** Ship the four installation routes on Windows, macOS and Linux, the tested dashboard bound to the release, the [[RDM-002-starter-kit-update|Starter Kit update]] and the [[RDM-003-inbox-and-archive-layout|inbox and archive layout]], which comes first.

**Version and order.** The release is Systems42 `v0.8.0` with metamodel 9 ([[DR-055-systems42-uses-semantic-versioning-the-metamodel-counts-revi|DR-055]]).

1. Metamodel 0.9 becomes 9: the version file, the step renamed to `0.8-to-9`, the docs, and a dashboard release that lists 9 among its supported versions, pinned here.
2. The release candidate `v0.8.0-rc.1`. The release workflow checks an update from `v0.1.0-rc.3`, the first run of the step `0.8-to-9`. A test on Windows covers install, that update and the dashboard in PowerShell.
3. `v0.8.0`, tagged on the commit of the release candidate once its tests pass.
4. Version 1.0 is planned for early January 2027.
