---
id: SRC-055
type: source
title: Starter Kit releases, installation, and platform support
status: captured
created: 2026-12-18
updated: 2026-12-18
tags: [source]
source-type: document
origin: archive/captured/delivery-releases-with-a-manifest.md
captured: 2026-12-18
sha256: 9721e1638c41fb2e943c9b1f13e6dd0524b1e15da10c1e3e7283d1a9708db9fa
captured-pages: ["[[FR-050-install-systems42-into-a-repository]]", "[[FR-051-install-systems42-into-an-empty-repository]]", "[[FR-052-install-systems42-into-an-existing-repository-without-changi]]", "[[FR-042-carry-method-changes-into-derived-projects]]", "[[FR-060-install-systems42-from-a-source-checkout]]", "[[FR-061-start-systems42-from-a-release-zip]]", "[[FR-062-install-systems42-through-a-setup-skill]]", "[[FR-063-install-systems42-from-the-terminal]]", "[[QR-011-install-and-bootstrap-on-windows-macos-and-linux]]", "[[DR-050-build-one-manifest-backed-starter-kit-per-release]]", "[[DR-037-agents-md-and-agents-skills-as-canonical-locations]]", "[[BB-008-starter-kit-release-builder-and-installer]]", "[[DT-002-starter-kit]]", "[[CTX-001-systems42-scope]]", "[[FR-064-update-an-installed-starter-kit]]", "[[FR-065-start-the-dashboard-tested-with-the-starter-kit]]", "[[FR-040-evolve-the-method]]", "[[FR-010-requirements-dashboard]]", "[[QR-002-harness-independence]]", "[[BB-004-product-export-and-sync]]"]
---

# Starter Kit releases, installation, and platform support

Proposal for the Starter Kit release, four install routes, platform checks, and the dashboard pin.

## Decisions in the opening round

- Keep FR-050 as the parent feature. Give the four installation routes independent stories so each can be changed and delivered separately. Keep the existing repository criteria applicable across routes.
- Specify upgrades separately under FR-042. They can be delivered after first installation ships.

## Closing round

1. **Setup-skill harnesses.** Launch this route for Codex and Claude Code. OpenCode remains in the general Starter Kit compatibility checks.
2. **Dashboard override during a kit update.** Preserve an explicit override unless the user agrees to reset it to the new kit’s tested dashboard version.
3. **Update, sync, and harvest.** Call the end-user workflow for moving between Starter Kit releases `update`. Reserve `sync` and `harvest` for maintainers and contributors. Work out their use of the installed baseline during the update design.

## Review follow-up

- Keep the four install stories. Give [[FR-064-update-an-installed-starter-kit]] and [[FR-065-start-the-dashboard-tested-with-the-starter-kit]] separate acceptance criteria. Record the planned handoff from [[BB-004-product-export-and-sync]] to [[BB-008-starter-kit-release-builder-and-installer]] for project creation.
- Keep [[DR-050-build-one-manifest-backed-starter-kit-per-release]] as the release decision, including dashboard pin ownership. Record the change from symlinks to generated skill files in [[DR-037-agents-md-and-agents-skills-as-canonical-locations]].
