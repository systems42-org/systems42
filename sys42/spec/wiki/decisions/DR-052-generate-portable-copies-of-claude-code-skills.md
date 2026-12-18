---
id: DR-052
type: decision-record
title: Generate portable copies of Claude Code skills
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
drivers: ["[[FR-049-keep-each-loop-s-procedure-in-one-skill]]", "[[FR-060-install-systems42-from-a-source-checkout]]", "[[QR-011-install-and-bootstrap-on-windows-macos-and-linux]]"]
amends: ["[[DR-037-agents-md-and-agents-skills-as-canonical-locations]]", "[[DR-049-systems42-lives-in-one-visible-sys42-folder-with-method-spec]]"]
superseded-by: []
---

# Generate portable copies of Claude Code skills

> follows [[MADR]]

## Context and Problem Statement

The canonical skills live in `.agents/skills/`. Their symlinks under `.claude/skills/` require symlink support on checkout or extraction. Claude Code must discover the new-project skill in a fresh Windows clone without symlink privileges.

## Considered Options

1. Keep symlinks and require Windows users to enable them.
2. Generate regular files for Claude Code from the canonical skills.

## Decision Outcome

Use the second option in both the checkout and the packaged release. Keep `.agents/skills/` as the sole authoring location and generate matching skill files under `.claude/skills/`. CI fails when files are missing or differ. The later upgrade design accounts for older managed symlinks.
