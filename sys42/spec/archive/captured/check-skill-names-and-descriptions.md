# Check skill names and descriptions against the Agent Skills spec in make test

GitHub issue https://github.com/systems42-org/systems42/issues/202, copied on 12 December 2026.

The Agent Skills spec limits a skill's `description` to 1–1024 characters, and its `name` must match the skill's folder. Agents that enforce the spec skip a skill that breaks it. @psartini found this in systems42-org/systems42-dashboard#272: Vibe did not load the old `requirements-wiki` skill, whose description had 1329 characters. Claude Code loads such a skill without a warning, so nobody notices.

Today all eight `sys42-*` skills pass (the longest description has 663 characters), but nothing keeps it that way.

**Proposal:** a check in `maintainer/`, run by `make test`, that reads the frontmatter of every `.agents/skills/*/SKILL.md` and fails when
- `name` differs from the folder name, or
- `description` is empty or longer than 1024 characters.

`argument-hint` stays allowed: Claude Code shows it as the input hint, and other agents skip it.

