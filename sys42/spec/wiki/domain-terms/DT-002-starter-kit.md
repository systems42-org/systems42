---
id: DT-002
type: domain-term
title: Starter Kit
status: draft
created: 2026-10-06
updated: 2026-12-20
sources:
- "[[SRC-055-starter-kit-releases-installation-and-platform-support]]"
- '[[SRC-004-additional-requirements]]'
- '[[SRC-058-the-starter-kit-version-follows-the-metamodel-version]]'
related:
- '[[GOAL-001-systems42-vision]]'
- '[[DT-001-living-spec]]'
- '[[CTX-001-systems42-scope]]'
- '[[CON-002-open-source]]'
- '[[CON-003-systems42-is-built-with-systems42]]'
- '[[BB-008-starter-kit-release-builder-and-installer]]'
- '[[DR-055-systems42-uses-semantic-versioning-the-metamodel-counts-revi]]'
tags:
- domain-term
aliases:
- systems42 starter kit
- GLO-002
- GLO-002-starter-kit
bounded-context: Systems42
agreed: false
stereotype: null
---

# Starter Kit

**Definition.** The open-source deliverable that packages the Systems42 method
into a ready-to-use vault: a Karpathy-pattern wiki (inbox and archive + `wiki/` + schema)
plus a compatible dashboard release. GitHub Releases distributes the versioned ZIP, installer, and setup skill. See [[FR-050-install-systems42-into-a-repository]] for the installation routes.

**In context.** One of the in-scope deliverables on
[[CTX-001-systems42-scope|CTX-001]], alongside the Systems42 Users Guide
(modelled on bmad-method.org) and worked examples (modelled on
examples.arc42.org) — [[SRC-004-additional-requirements|SRC-004]]. It is the
free, self-serve artifact meant to trigger the maintainers' consulting and
training offerings, which are out of scope ([[CON-002-open-source|CON-002]]).

**Distinguish from.** Systems42 the *method/framework* (what this vault
specifies) vs. the Starter Kit the *shipped artifact* (one way of adopting the
method). The product is Systems42: a release carries the Systems42 version,
and the Starter Kit bundles it ([[DR-055-systems42-uses-semantic-versioning-the-metamodel-counts-revi|DR-055]]). This vault is itself the source from which the
Starter Kit is derived ([[CON-003-systems42-is-built-with-systems42|CON-003]]).
