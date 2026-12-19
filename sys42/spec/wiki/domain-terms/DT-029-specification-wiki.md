---
id: DT-029
type: domain-term
title: Specification wiki
status: draft
created: 2026-12-05
updated: 2026-12-19
sources: ["[[SRC-043-meta-directory-definitions]]"]
related: ["[[DT-001-living-spec]]", "[[DR-049-systems42-lives-in-one-visible-sys42-folder-with-method-spec]]", "[[DT-036-project-convention]]", "[[DT-038-inbox]]", "[[DT-039-archive]]"]
tags: [domain-term]
aliases: []
translations: {}
bounded-context: Systems42
agreed: false
stereotype:
---

# Specification wiki

**Definition.** The folder structure that holds a [[DT-001-living-spec|living spec]] together with the method that maintains it: the sources, the typed wiki pages, the method (schema, templates, anchors, metamodel, scripts) and the project's own adaptations.

**In context.** It follows the Karpathy LLM-wiki pattern: humans supply sources, the agent writes and links the pages, the method governs how. An install of Systems42 creates one specification wiki per [[DT-037-home-repository|home repository]], in one folder ([[DR-049-systems42-lives-in-one-visible-sys42-folder-with-method-spec|DR-049]]). It is the Obsidian vault and what the dashboard reads.

**Distinguish from.**
- *[[DT-001-living-spec|Living spec]]*: the concept of a specification that stays the single source of truth. The specification wiki is the structure that holds one.
- *[[DT-002-starter-kit|Starter Kit]]*: what is shipped. The specification wiki is what an install creates.
