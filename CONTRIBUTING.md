# Contributing to systems42

## Ask a question

Ask questions and share ideas in [GitHub Discussions](https://github.com/systems42-org/systems42/discussions). Keep issues for bugs and concrete improvements.

## Report a bug or suggest an improvement

Check the [open issues](https://github.com/systems42-org/systems42/issues) before opening a new one. For a bug, include the systems42 version or commit, the steps to reproduce it, and what you expected to happen. For an improvement, describe the problem you ran into and what would help.

Report dashboard-specific bugs and ideas in the [dashboard repository](https://github.com/systems42-org/systems42-dashboard/issues).

## Propose a change

Read the [repository instructions](AGENTS.md) before editing. The [method](sys42/method/README.md) contains the schema, templates, and tools that ship into projects. The [specification wiki](sys42/spec/index.md) describes systems42 itself. If your change touches the wiki, follow its [editing and review conventions](sys42/method/AGENTS.md).

Open a pull request for changes to the method or its skills. Describe what changed and why, link the relevant issue if there is one, and list the checks you ran.

## Run the checks

Run `make test` from the repository root for method and tooling changes. If you change the metamodel or templates, run `make lint` as well. If `uv` is installed, the Makefile uses it to provide Python 3.12 and PyYAML. Otherwise, make sure `python3` is Python 3.12 or newer and has PyYAML installed.
