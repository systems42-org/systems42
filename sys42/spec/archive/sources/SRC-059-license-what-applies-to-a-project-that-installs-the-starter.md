---
id: SRC-059
type: source
title: "License: what applies to a project that installs the Starter Kit"
status: captured
created: 2026-12-22
updated: 2026-12-22
tags: [source]
source-type: ticket
origin: archive/captured/license-what-applies-to-a-project-that-installs-the-starter-kit.md
captured: 2026-12-22
sha256: 2a659c4d6abf97e6b5f9e71568340089aec3241e17c1d2a2afd313ba9380c6f4
captured-pages: ["[[DR-056-the-method-is-under-cc-by-sa-4-0-a-project-s-own-content-is]]", "[[CON-002-open-source]]", "[[FR-051-install-systems42-into-an-empty-repository]]"]
---

# License: what applies to a project that installs the Starter Kit

GitHub issue [systems42#226](https://github.com/systems42-org/systems42/issues/226) with its two comments, and two comments from [systems42#235](https://github.com/systems42-org/systems42/pull/235): the method returns to CC BY-SA 4.0, and a project's own content carries no conditions.

## Decisions in the opening round

- Gernot Starke's proposal of 20 December 2026 in systems42#226 is the decision.
- Systems42's own specification wikis are under CC BY-SA 4.0, like the method.
- In `sys42/custom/` the origin decides, not the folder. What a project writes there itself is its own. A copied method file stays under CC BY-SA 4.0 wherever it sits.

## Closing round

1. **Licence file as an acceptance criterion.** FR-051 lists the licence of the method and its scripts among the kit contents. Its implementation claim comes under the drift check until it is verified again.
2. **The separate downloads.** `sys42-install.zip` carries a copy of the licence file. `install.py` holds the full MIT text in a comment, because whoever passes the file on has to include it.
3. **Status of DR-056.** It stays `draft` in this capture and is promoted to `accepted` in the implementation pull request.
4. **Peter Hruschka.** DR-056 names Gernot Starke and Peter Gerstbach as decision-makers. "Consulted" and "informed" stay empty until Peter Hruschka has been told.
5. **Website and documentation site.** A separate pull request in systems42.org-site corrects the licence page. The sites' own text and images stay under CC BY 4.0, because they are not part of the method.
6. **Conditions for unchanged files.** The three sentences stay the summary. The licence files state the full conditions below them, which also ask for credit when an unchanged method file is passed on.
7. **Bundled Obsidian themes.** The licence files name them as third-party. A GitHub issue settles whether the Starter Kit needs them. Peter Gerstbach prefers to remove them if it does not.
