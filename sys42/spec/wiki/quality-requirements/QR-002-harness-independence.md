---
id: QR-002
type: quality-requirement
title: Harness independence
status: draft
created: 2026-10-07
updated: 2026-12-18
sources: ["[[SRC-004-additional-requirements]]", "[[SRC-055-starter-kit-releases-installation-and-platform-support]]"]
related: ["[[QR-001-model-independence]]", "[[DT-002-starter-kit]]", "[[ISS-003-standard-definition-for-review-ready-spec]]", "[[ISS-007-pass-thresholds-for-model-and-harness-independence]]"]
tags: [quality-requirement]
dimensions: [flexible]
priority: should
testable: true
---

# Harness independence

**Q42 dimensions.** Flexible. Systems42 does not depend on any one agentic
coding harness. It relies only on what every such harness offers: reading and
writing files, running shell commands (the Python scripts, `git`), loading the
project's instructions and loading skills on demand. Features of one harness,
such as hooks, subagents, question tools, slash-command arguments or MCP
servers, may make a run more convenient, but no step depends on them.

**Scenario (Q42 quality scenario).**
- **Source.** A team adopting Systems42.
- **Stimulus.** The team uses Systems42 in its harness of choice.
- **Environment.** Normal use of the [[DT-002-starter-kit|Starter Kit]] in a
  harness that reads and writes files, runs shell commands, reads `AGENTS.md`
  and loads Agent Skills from `.agents/skills/`.
- **Response.** The reference capture (one example source → wiki pages)
  completes. No step needs a feature that only one harness offers.
  Harness-specific files are thin adapters only, for example `CLAUDE.md`,
  which imports `AGENTS.md`, and the skill adapters in `.claude/skills/`.
- **Measure.** The resulting wiki **passes the audit without contradictions**
  (as in [[QR-001-model-independence|QR-001]]), revisited at each release:
  - **Must pass:** Claude Code, Codex and OpenCode as harnesses, two frontier
    models of different vendors and one local LLM. A first cross run confirms
    the set (human decision, 2026-12-02,
    [[ISS-007-pass-thresholds-for-model-and-harness-independence|ISS-007]]).
  - **Should pass:** GitHub Copilot, Mistral Vibe and Google Antigravity. A
    failure here is an Issue, not a release blocker (human decision,
    2026-12-07).
  - Any other harness that meets the environment above should work. It is
    not tested.

**Applies to.** The Starter Kit, its skills, scripts and `AGENTS.md`.
**Tensions.** Convenient features of one harness (hooks, subagents, its own
skill folder such as `.claude/skills/`) vs. a method that runs without them.
