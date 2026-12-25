# systems42

[![Latest release](https://img.shields.io/github/v/release/systems42-org/systems42?label=release)](https://github.com/systems42-org/systems42/releases/latest)

Requirements and architecture documents go stale as soon as building starts. With AI coding agents, code changes faster than anyone updates the docs, and the agents work without a current picture of what to build and why.

systems42 is an open-source method for software teams that want to keep requirements and architecture current as they build. An AI agent turns interviews, notes, and decisions into a linked Markdown specification wiki structured around [req42](https://req42.de/) and [arc42](https://arc42.org/). The wiki lives alongside your code, where the team can review changes and browse the specification in the dashboard.

- **One spec, seventeen sections**, built on req42 and arc42
- **Plain Markdown in your Git repo**, reviewed like code
- **Agent skills for three loops**: Capture raw input, Inspect the spec, Resolve open issues
- **Humans decide, AI executes**: strategic choices stay with the team
- **A dashboard** to browse vision, requirements, architecture and open issues
- **Open source**: code under MIT, method under CC BY-SA 4.0

[Website](https://systems42.org/) · [Dashboard demo](https://dashboard.systems42.org/demo/) · [Discussions](https://github.com/systems42-org/systems42/discussions)

[![systems42 dashboard showing the project vision, requirements, architecture, and open issues](maintainer/assets/dashboard-home.webp)](https://dashboard.systems42.org/demo/)

## Install

With Git, curl, and Python 3.12 or newer, run this from the root of your Git repository on macOS or Linux to install the latest stable Starter Kit.

```sh
(
  installer_dir=$(mktemp -d) || exit 1
  trap 'rm -rf "$installer_dir"' EXIT
  curl -fsSL https://github.com/systems42-org/systems42/releases/latest/download/install.py \
    -o "$installer_dir/install.py" &&
    python3 "$installer_dir/install.py" install
)
```

Open your project in your AI coding agent and ask it to run `sys42-bootstrap` to set up the wiki. See [Getting Started](sys42/method/docs/GETTING-STARTED.md#installing-a-starter-kit-release) for Windows, ZIP installation, and Bootstrap prerequisites.

## Explore the repository

- [The systems42 method](sys42/method/README.md) contains the schema, templates, and tools for running a specification wiki. The [agent skills](.agents/skills/) guide the agent through the work.
- [The systems42 specification](sys42/spec/index.md) is a worked example. We use systems42 to specify systems42 itself.
- [The dashboard](https://github.com/systems42-org/systems42-dashboard) has its own repository.

## Contribute

Report bugs and suggest improvements in [GitHub Issues](https://github.com/systems42-org/systems42/issues). See the [contribution guide](CONTRIBUTING.md) for how to propose changes and run local checks.

## License

Code is under the MIT License, the method and our own wiki under CC BY-SA 4.0.

1. **Your content is yours**, also when it is written from our templates. You never have to publish it. We do not treat it as an adaptation.
2. **Change the method inside your organisation as you like.** Nothing has to be published.
3. **If you pass a changed method on to others**, name systems42 and use the same license.

[LICENSE](LICENSE) says what to do when you pass files on. Third-party files retain their own licenses.
