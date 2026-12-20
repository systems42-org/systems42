# The Starter Kit version follows the metamodel version

Note from 20 December 2026, written by Claude from a discussion with pgerstbach on 19 and 20 December, after RDM-002 (update) and RDM-003 (inbox and archive, metamodel 0.9) were merged and before the first stable Starter Kit release. Only pre-releases exist so far: v0.1.0-rc.1 to v0.1.0-rc.3, all at metamodel 0.8.

## The question

The first stable release was planned as v0.1.0. The project is further along than 0.1 suggests, so pgerstbach proposed going live with 0.7 or 0.8. The Starter Kit and the metamodel each have a version, and the metamodel is at 0.9. Migration steps are named after metamodel versions (`0.8-to-0.9.py`), and the docs speak of "a project at metamodel 0.8". A kit v0.8.0 that ships metamodel 0.9 invites the wrong reading: "my project is on 0.8, so I need the step 0.8 to 0.9".

The two numbers drift apart anyway once a kit release changes only skills or docs. The alternative is to keep them in sync.

## Proposal

- **The Starter Kit's minor version is the metamodel version.** Kit 0.9.x ships metamodel 0.9; kit 0.10.x ships metamodel 0.10.
- **The patch version counts every other release**: skills, docs, scripts, the dashboard pin. A patch is not limited to bug fixes; a new skill feature is a patch too.
- **Pre-releases are `vX.Y.0-rc.N`.** The stable release is tagged on the same commit as its last release candidate.
- The kit's version is no longer chosen freely: the first stable release takes the metamodel version it ships.

**For.** Dashboard compatibility depends on the metamodel, so the kit version tells at once which dashboard fits. Migration steps read directly: from kit 0.9.x to 0.10.x runs `0.9-to-0.10`.

**Against.** A patch no longer means "bug fixes only". The kit version follows the metamodel: a metamodel 1.0 forces a kit 1.0, and the other way round. While both are at 0.x this weighs little.

## The release sequence that follows

More metamodel changes are planned before the first stable release.

1. Tag `v0.9.0-rc.1` now. It is the first real test of the step 0.8 to 0.9: the release workflow checks an update from v0.1.0-rc.3. A Windows test of install, update and the dashboard in PowerShell goes with it.
2. Every further metamodel change ships its frozen step and its own release candidate, such as `v0.10.0-rc.1`. Each release candidate checks the update from the previous one, so `update` is tested with every change, and a project on a release candidate keeps up without manual work.
3. The first stable release follows the last planned metamodel change.

## How projects from before the first release keep up

- A project installed from a release, pre-releases included, has an install manifest and moves on with `install.py update`, which runs every pending migration step.
- A project created with `make new` or kept with `sync` has no manifest. It moves with `install.py migrate` per metamodel step, then `sync`.
- A project from before metamodel 0.8 takes the documented manual route through commit 38a597f and `migrate-layout.py`.

Open: no command gives a project created with `make new` or `sync` an install manifest, and `sync` refuses a project that has one. Such a project stays on `sync` and `migrate` unless it is installed anew. Whether that needs a command before the first stable release depends on whether existing projects are to move to `update`.
