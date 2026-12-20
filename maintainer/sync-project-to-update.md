# Moving a sync project to `update`

Projects made with `new-project.sh` and kept current with `make sync` have no
`sys42/method/install-manifest.json`, so `install.py update` cannot tell their
Systems42 files from local edits. Move such a project once, to a published
release, and use `update` from then on. Tried on shop-example with v0.8.0.

1. **Sync to the release.** In a checkout of the release tag, set
   `dashboard_version:` in the project's `sys42/sys42.yaml` to the version in
   that checkout's `sys42/method/dashboard-release.json`, then run
   `make sync TARGET=<project>` (after `migrate`, if the project's metamodel is
   older). Commit.
2. **Copy two files from the release ZIP** (`systems42-starter-kit.zip`) into
   the project: `sys42/method/install-manifest.json` and
   `sys42/method/dashboard-release.json`. `sync` ships neither.
3. **v0.8.0 only:** its manifest records every script except the `.sh` files
   as not executable. Run
   `chmod 644 sys42/method/scripts/metamodel-lint.py sys42/method/scripts/new-page.py`.
   Commit steps 2 and 3 together.
4. **Check.** Every file the manifest marks `"owner": "systems42"` must match
   its `sha256` (and its executable bit, outside Windows). Files the project
   owns may differ. A mismatch would make `update` report a conflict.

The next release then comes with `install.py update --release <tag>`.
