---
id: DR-045
type: decision-record
title: The product is multilingual; the project language selects
status: accepted
created: 2026-12-05
updated: 2026-12-05
sources: []
related: ["[[CON-005-ubiquitous-language-is-english]]", "[[BB-004-product-export-and-sync]]", "[[FR-042-carry-method-changes-into-derived-projects]]", "[[DR-044-types-and-stereotypes-hold-the-rules-templates-hold-only-the-page]]"]
tags: [decision-record]
aliases: []
kind: architecture
decided: 2026-12-01
decision-makers: [Peter Gerstbach, Gernot Starke]
consulted: []
informed: []
drivers: ["[[QR-009-translatable]]", "[[QR-010-small-agent-context]]", "[[FR-042-carry-method-changes-into-derived-projects]]"]
amends: ["[[DR-007-req42-as-umbrella-anchor]]", "[[DR-011-method-and-reference-layer]]"]
superseded-by: []
---

# The product is multilingual; the project language selects

> follows [[MADR]]

## Context and Problem Statement

A wiki's language is a per-project choice ([[CON-005-ubiquitous-language-is-english|CON-005]] records meta's). The product did not follow it: every new wiki shipped German, the req42 framework text in `docs/req42/`, German section names in its README and the anchor, and German labels in the metamodel. An English project could not switch it off, and every sync brought it back. The trigger was isaqb-atrium, which is to be English-only. At the same time, many DACH organisations work in German, and arc42 and req42 have official German translations. [meta#65](https://github.com/systems42-org/systems42/issues/65) asks which language the product speaks and where German lives.

## Considered Options

1. **A. English product.** German stays in meta only.
2. **B. Bilingual product, as before.** An English project removes German by hand after every sync.
3. **C. new and sync ship only the project's language.**
4. **D. Multilingual product.** Everything ships; each project names its language, and every consumer reads only that one.

## Decision Outcome

Chosen option: **D**, because it keeps the German the DACH audience needs and lets an English project see none of it, without a copy step per language.

- **One setting.** `language:` in `_system/wiki.yaml`, a two-letter ISO 639-1 code. `new` writes it (`en` unless `--language` says otherwise). `sync` stops while it is missing, since a project may record its language only in `AGENTS.md`, which sync replaces. The metamodel check rejects a missing or unknown code.
- **Instructions defer to it.** `AGENTS.md`, the capture and bootstrap workflows and the skills say "the project language", never "English". Agents ask when it is missing.
- **Page text per language.** Templates live in `_system/templates/<language>/`, with English as the fallback per file ([[DR-044-types-and-stereotypes-hold-the-rules-templates-hold-only-the-page|DR-044]]).
- **Labels per language.** A metamodel page or framework section carries its title in other languages as `translations: {de: …}` (metamodel 0.6). The dashboard shows the title in the project language, else English.
- **No reading copies.** The product ships no framework text of its own. The [[req42]] anchor is the version agents read; the full text, in every language its authors publish, is upstream and linked from the framework page. `docs/req42/` is removed.
- **Machinery stays English:** `AGENTS.md`, workflows, skills, anchors, the metamodel's own text.

### Consequences

- Good: an English project reads no German. Once the dashboard picks labels by `language:` ([systems42-dashboard#273](https://github.com/systems42-org/systems42-dashboard/issues/273)), it shows no German metamodel labels either, and a German project sees German ones; until then the dashboard shows the German ones in every project. A page's own `translations:` stay visible: they are the project's content, such as the German titles isaqb-atrium keeps for its domain terms. German templates come once `_system/templates/de/` ships; until then a German project starts from the English templates and writes in German.
- Good: a new language is a translated copy of `_system/templates/en/` plus a `translations:` entry per type and section.
- Good: one fewer copy to keep in step with req42; the anchor and the upstream text cannot drift apart from a third version.
- Bad: inline `translations:` grow every metamodel page by one entry per language, against [[QR-010-small-agent-context|QR-010]]. Acceptable for a few short labels; with many languages, a catalog per language (`_system/i18n/<lang>.yaml`) would replace them.
- Bad: projects created before this change must add `language:` before their next sync. Their copy of `docs/req42/` stays as a file of their own, since sync never deletes in `docs/`; sync names it so they can delete it.
- Neutral: the dashboard must read `language:` to choose the labels it shows, a change in its own repository.

### Confirmation

`test-new-project.sh` checks that `new` writes the setting, refuses a malformed code, and that `sync` stops without it. `metamodel-lint.py` checks the setting and every `translations:` key against ISO 639-1.

## Pros and Cons of the Options

- **A** is the smallest change, but deletes official translations the DACH audience needs and that would have to come back.
- **B** costs nothing now, but every English project repeats the clean-up after every sync.
- **C** keeps projects small, but makes `new` and `sync` language-aware copy tools, and a project that changes language must re-sync. Files on disk cost an agent nothing as long as it does not read them, so filtering by reading is enough.

## More Information

Direction agreed on [meta#65](https://github.com/systems42-org/systems42/issues/65) (2026-12-01). The design draft is [multilanguage-design.md](https://github.com/systems42-org/systems42/blob/3e4d4b03c39732eee7b48ba0441c24e0cf95b307/sys42/spec/inbox/multilanguage-design.md); it proposed language folders for the reading copies and a label catalog, both replaced here by removing the copies and by inline `translations:`. The trial branch `product/english-only` served as the checklist of every place German shipped.

Amends [[DR-007-req42-as-umbrella-anchor|DR-007]]: there is no longer a mirror under `docs/req42/`; the anchor links the upstream text. Amends [[DR-011-method-and-reference-layer|DR-011]]: `docs/` keeps distilled references such as `docs/methods/`, but none for req42.
