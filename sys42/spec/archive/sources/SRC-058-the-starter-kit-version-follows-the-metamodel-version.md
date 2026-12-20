---
id: SRC-058
type: source
title: The Starter Kit version follows the metamodel version
status: captured
created: 2026-12-20
updated: 2026-12-20
tags: [source]
source-type: document
origin: archive/captured/starter-kit-version-follows-the-metamodel.md
captured: 2026-12-20
sha256: 94da1fc1de24c9aa4597a0878df6c4b9908d511957ddaea82951ff78c056dc8f
captured-pages: ["[[DR-055-systems42-uses-semantic-versioning-the-metamodel-counts-revi]]", "[[RDM-001-first-starter-kit-release]]", "[[RDM-002-starter-kit-update]]", "[[DT-002-starter-kit]]"]
---

# The Starter Kit version follows the metamodel version

A note Claude wrote from a discussion with Peter Gerstbach before the first stable Starter Kit release: the kit version follows the metamodel version, the release sequence that follows, and how projects from before the first release keep up.

## Decisions in the opening round

- The version scheme becomes a decision record for review by Gernot Starke. The release sequence goes into RDM-001. Whether projects created with `make new` or `sync` need a way onto `update` goes into the closing round.
- A release that changes only skills, docs, scripts or the installer raises the patch version, also when it breaks something. The changelog marks a breaking change. The rule is reviewed before 1.0.
- 1.0 remains possible as a deliberate statement. Kit and metamodel move to 1.0 together, with an empty migration step if the metamodel does not change.
- The first stable release is `v0.9.0`, after `v0.9.0-rc.1` has been tested. Planned metamodel changes follow as `v0.10.0`.

## Closing round

1. **Who decides DR-055.** Peter Gerstbach now, with the record in review. Gernot Starke reviews it in the pull request. Once he agrees, he is added to `decision-makers` and the record becomes `accepted` in the same pull request.
2. **`update` ships with the first release.** RDM-001 and RDM-002 say so: RDM-002 belongs to the release `v0.9.0`.
3. **"The second Starter Kit release"** in DR-054, DT-038, the capture skill and the changelog is the first release after `v0.9.0`, whether `v0.9.1` or `v0.10.0`. The texts stay as they are.
4. **A project created with `make new` or `sync` moves to `update`** without a new command: bring it to a release tag with `migrate` and `sync` from a checkout of that tag, commit, then copy that release's `sys42/method/install-manifest.json` into it and commit. To be tried on a real project with `v0.9.0-rc.1` and described in the Getting Started guide.
5. **The release workflow checks the version.** The `assemble` job is to stop when the tag's minor version differs from the metamodel version. A small change in its own pull request after this one; until then the maintainer checks by hand ([[DR-055-systems42-uses-semantic-versioning-the-metamodel-counts-revi#Confirmation|DR-055]]).
6. **Which version.** The product is Systems42, and the Starter Kit is the bundle that ships it. The version is the Systems42 version, so DR-055 is titled "The Systems42 version follows the metamodel version", and DT-002 says that the Starter Kit bundles a Systems42 release.
7. **Option 4 instead of the coupled version.** Comparing the alternatives, Peter Gerstbach chose semantic versioning for Systems42 and a whole number for the metamodel that counts revisions, like database migrations. His reasons: the metamodel is the most visible part that breaks specifications and makes projects migrate, but skills can break a user's work too, so the Systems42 version has to show either. A whole number for the metamodel looks clean and reads like database migration versions. A revision may be additive, with an empty step. This replaces the opening-round decisions on the patch rule, 1.0 and `v0.9.0`, the version check of item 5 and the title in item 6. Items 2, 3 and 4 now concern `v0.8.0` and its release candidate `v0.8.0-rc.1`.
8. **The metamodel continues at 9**, after 0.8. The step becomes `0.8-to-9`.
9. **The first stable release is `v0.8.0`.** Version 1.0 is planned for early January 2027.
