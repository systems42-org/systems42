---
id: SRC-049
type: source
title: "How Systems42 is delivered: installed into a repository"
status: captured
created: 2026-12-11
updated: 2026-12-11
tags: [source]
source-type: document
origin: archive/captured/delivery-install-into-repository.md
captured: 2026-12-11
sha256: 983a6638d3cd25bc35134575f9e92c4d2c58f2bd59ceb2a1e1a4e950b661a69b
captured-pages: ["[[DR-047-systems42-installs-into-a-repository]]", "[[DR-048-one-living-spec-per-system-in-a-home-repository]]", "[[DR-049-systems42-lives-in-one-visible-sys42-folder-with-method-spec]]", "[[DT-037-home-repository]]", "[[FR-050-install-systems42-into-a-repository]]", "[[FR-051-install-systems42-into-an-empty-repository]]", "[[FR-052-install-systems42-into-an-existing-repository-without-changi]]", "[[FR-053-name-the-code-repositories-a-spec-covers]]", "[[FR-054-name-the-code-repository-of-a-delivery]]", "[[FR-029-implement-requirements]]", "[[FR-049-keep-each-loop-s-procedure-in-one-skill]]"]
---

# How Systems42 is delivered: installed into a repository

A maintainer's note from 10 December 2026, written by Claude from a discussion with Peter Gerstbach on 7 to 10 December: Systems42 installs into a repository, one living spec per system in a home repository, and one visible `sys42/` folder with `method/`, `spec/` and `custom/`. Releases with a manifest and the commit policy were split off into their own sources on 10 December. Gernot Starke agreed in [meta#193](https://github.com/systems42-org/systems42/issues/193) ("go for it"); Peter Hruschka is still to agree.

## Closing round
1. Does a code repository that is not the home repository get anything installed? → Open, as an open point in [[FR-053-name-the-code-repositories-a-spec-covers]], no Issue. It matters once Implement serves several repositories, after 1.0.
2. How do people who are not developers work in a repository with branch protection? → Deferred to the capture of the commit-policy source (`raw/delivery-spec-changes-travel-with-the-code.md`). It was extended there: a project chooses its branching strategy, and working without Git is an open question.
3. How do `meta`, systems42-dashboard and isaqb-atrium move to the new layout? → No page. `meta` moves in the pull request that implements [[DR-049-systems42-lives-in-one-visible-sys42-folder-with-method-spec]], tracked by [meta#193](https://github.com/systems42-org/systems42/issues/193). systems42-dashboard gets an Issue in its own repository at the end. isaqb-atrium is legacy and out of scope (decided later in the same run).
4. Remove the assumption in [[FR-049-keep-each-loop-s-procedure-in-one-skill]] that installing into an existing repository is not described? → Yes, it now refers to [[FR-052-install-systems42-into-an-existing-repository-without-changi]]. Its meaning did not change.
5. A planned building block for the installer? → Not now. It comes with the capture of the source on releases, which decides how the installer knows its files.

## Decisions in the opening round
- Hruschka's directory definitions (`raw/meta-directories-reworked.md`) get a capture run of their own, after this one.
- Three decision records, one per decision: install into a repository ([[DR-047-systems42-installs-into-a-repository]]), one spec per system ([[DR-048-one-living-spec-per-system-in-a-home-repository]]), the `sys42/` layout ([[DR-049-systems42-lives-in-one-visible-sys42-folder-with-method-spec]]).
- The decision records stay at `review` on `main`, with Peter Gerstbach and Gernot Starke as decision makers and Peter Hruschka consulted. They become `accepted` in the pull request that implements them.
- [[DR-049-systems42-lives-in-one-visible-sys42-folder-with-method-spec]] amends [[DR-037-agents-md-and-agents-skills-as-canonical-locations]] and [[DR-028-systems42-built-with-itself]] instead of replacing them. Their amendment sections follow once the records are accepted.
- How a delivery names its code repository and commit stays open. [[DR-048-one-living-spec-per-system-in-a-home-repository]] states the principle, [[FR-054-name-the-code-repository-of-a-delivery]] (Could) holds the need with the mechanism as an open point, and [[FR-031-track-requirement-delivery]] stays unchanged. Without the repository, a delivery means the home repository, so later support needs no migration.
- 1.0 ships both the install into an empty and into an existing repository (both Must). They are built one after the other, the empty repository first.
- Five requirements: [[FR-050-install-systems42-into-a-repository]] (feature, Must), [[FR-051-install-systems42-into-an-empty-repository]] (Must), [[FR-052-install-systems42-into-an-existing-repository-without-changi]] (Must), [[FR-053-name-the-code-repositories-a-spec-covers]] (Should), [[FR-054-name-the-code-repository-of-a-delivery]] (Could, under [[FR-029-implement-requirements]]). Upgrading stays [[FR-042-carry-method-changes-into-derived-projects]].
- `raw/ingested/` becomes `raw/captured/`, recorded in [[DR-049-systems42-lives-in-one-visible-sys42-folder-with-method-spec]], which now amends [[DR-008-raw-inbox-ingested-archive]]. The rename lands in the same pull request as the move to the `sys42/` layout, together with systems42-dashboard, which reads the folder.
- In the same pull request, the source record's relation `ingested-pages` becomes `captured-pages` and its status `ingested` becomes `captured`, in `meta` and in systems42-dashboard. A rename, so a changelog entry, no decision record.
- One new term, [[DT-037-home-repository]], with "code repository" as its distinction. [[DT-002-starter-kit]] waits for the source on releases.
