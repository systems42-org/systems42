# A loop's procedure belongs in its skill

Note from 7 December 2026: a decision in MADR shape plus the concept for carrying it out. Not a decision record (see the end).

**Decision.** Every loop's procedure moves from `_system/workflows/` into the loop's own Agent Skill. The umbrella skill `requirements-wiki` goes away, and so does `grill-requirements`, whose questioning pass moves into `sys42-capture`. Every skill gets the prefix `sys42-`.

**Scope.** This meta repository and the two projects derived from it, systems42-dashboard and isaqb-atrium.

## Context and problem

A loop's procedure lives in up to three places today:

- **Workflow:** `_system/workflows/<loop>.md` holds the steps. There are eight workflows (Bootstrap, Capture, Implement, Inspect, Recover, Relations, Report, Resolve) of 22 to 182 lines, plus `clarify.md`, a five-line stub left from the rename of Clarify to Resolve.
- **Skill:** `.agents/skills/<name>/SKILL.md` says when it applies, names the checks the agent must not skip and points to the workflow. Only Capture, Implement and Recover have one.
- **Umbrella skill:** `requirements-wiki` lists the loops, repeats most of `AGENTS.md` and points to the workflows. Inspect, Report and Resolve run only through it. Bootstrap and Relations are not even in its list. Agents reach them only through `AGENTS.md` (Bootstrap) or other workflows (Relations).

`grill-requirements` and `new-project` already work differently: their whole procedure is in the `SKILL.md`.

The split costs me in practice: checks appear in two or three places and drift apart, nobody can tell where to change a loop, and five loops have no command of their own.

**Question:** Where does a loop's procedure live: in a workflow that a skill points to, or in the skill itself?

## Decision drivers

- One source for every procedure.
- Harness independence as in [QR-002](../wiki/quality-requirements/QR-002-harness-independence.md): no step depends on one harness.
- The agent loads only what the run needs.
- People can read the procedure.
- Systems42 is not live yet, so I can clean up now without a transition.

## Considered options

1. **Keep the split,** and give every loop a thin skill.
2. **Procedure in the skill:** each loop is a skill folder, with reference files in the folder for long procedures.
3. **Generate** the skills from one source with a script.

## Decision outcome

I choose **option 2**.

- Option 1 keeps the duplication and saves nothing: a skill loads only its name and description until it is invoked, so a separate workflow does not save context.
- Option 3 pays off only when harnesses need different formats. Today almost all read the same one.
- Option 2 is the pattern of Anthropic, the Agent Skills specification and most skill libraries (see *Evidence*).

I do not consider this final. If a reason for the split comes up, such as many skills sharing one procedure, I will change it back.

**Consequences**
- Good: one folder per procedure, no duplicated checks, a command for every loop.
- Bad: a migration that touches every live reference to a workflow path. A search finds `_system/workflows/` in about 40 files, some of them historical sources that stay as they are.
- Bad: Claude Code still needs the links in `.claude/skills/`, because it does not read `.agents/skills/` ([anthropics/claude-code#53950](https://github.com/anthropics/claude-code/issues/53950), closed as not planned).

## Concept

### Skills

Eight skills: seven for the loop procedures (Relations goes into Inspect) plus `sys42-new-project`. `requirements-wiki` and `grill-requirements` go away.

| Skill | Content |
|---|---|
| `sys42-bootstrap` | `bootstrap.md` |
| `sys42-capture` | `capture.md`, plus the questioning pass from `grill-requirements` as a reference file. Other long parts as reference files too |
| `sys42-implement` | `implement.md` |
| `sys42-inspect` | `inspect.md`, plus `relations.md` as a reference file. A Relations-only run: `/sys42-inspect relations`, or ask the agent to "check the relations" |
| `sys42-new-project` | `new-project`, renamed |
| `sys42-recover` | `recover.md` |
| `sys42-report` | `report.md` |
| `sys42-resolve` | `resolve.md` |

Short procedures go directly into the `SKILL.md`. Every current workflow is under 200 lines, well within Anthropic's guidance of about 500 lines for a `SKILL.md`.

### Skill names

Every skill gets the prefix `sys42-`, for example `/sys42-capture` and `/sys42-resolve`. Systems42 may one day install into an existing code repository, which usually has its own skills in `.agents/skills/`. Generic names like `capture`, `report` or `inspect` would collide with them. Other method libraries prefix their skills for the same reason (`openspec-…`, `bmad-…`, `gsd-…`).

- **Hyphen, not underscore.** The Agent Skills specification allows only lowercase letters, digits and hyphens in a skill name, and the name must match its folder ([specification](https://agentskills.io/specification)).
- **The prefix is technical only.** Docs and explanations keep the loop names (Capture, Resolve, …). A short table "loop → command" shows the skill names once.
- **Calling a skill.** A slash command needs the full name, because the harness resolves it before the model sees the text. Plain language such as "capture raw/interview.md" or "resolve ISS-012" reaches the right skill through its description, with or without the prefix.

### Shared rules

Some rules appear in several workflows today. **A rule so central that it applies to every edit goes into `AGENTS.md`, because every run reads it. A rule that belongs to one loop goes into that loop's skill.**

| Rule | Where |
|---|---|
| Diagrams follow their pages (update the diagrams that show a changed page in the same commit) | `AGENTS.md`, already there. Details such as the dashboard's diagram check go into `sys42-capture`. |
| Delivery drift (warn before changing an FR with `delivery: implemented` or `partial`, never restore the old value without the human) | `AGENTS.md`, one new sentence. It is not there yet. Capture, Resolve and Implement all edit FRs. The check itself (`delivery.py`) belongs to `sys42-inspect`. |
| Ask before you file an Issue | `AGENTS.md`. Today `AGENTS.md` contradicts itself: "Contradictions are not silently resolved" says to raise an Issue, "Issues are first-class, but ask before you file" says to ask the human first. The migration makes both say: ask first, file what stays open. The closing round's details go into `sys42-capture`. Recover keeps its own variant (one gap at a time). |
| Index (`_system/index.md` lists every page) | `AGENTS.md`, already there. |
| Concept identity (pages of different types with the same slug link each other) | `sys42-inspect`, in the Relations reference file. Capture names it in one sentence when it writes. |

### requirements-wiki

It is a leftover from the time before the loops had skills. Its description competes with the loop skills for the same requests. Its body repeats `AGENTS.md`, the workflows and the templates, and its scaffolding instructions are what `new-project` does today. Anything in it that exists nowhere else moves to `AGENTS.md` or to the skill it belongs to. An overview of the loops for people goes into the docs.

### grill-requirements

Capture is the only procedure that calls it: Capture's workflow and skill call it before any page is written. Bootstrap explicitly skips it, and no other loop uses it. People can also invoke it directly to pressure-test an idea outside a capture. Keeping it separate costs more than it gives:

- Its description says the agent must invoke it before writing any page from a source. That is Capture's job, so two skills claim the same request.
- It repeats rules that already live elsewhere: the three tests for a decision record and the language rule from `AGENTS.md`, and the delivery-drift warning from `capture.md`.
- It raises an Issue on a contradiction right away. That follows one of the two conflicting rules in `AGENTS.md` (see *Shared rules*).
- Capture already holds the second questioning pass, the closing round. Both passes in one skill make the difference clear: questions one at a time before writing, one batched round after.

So the questioning pass becomes a reference file in the `sys42-capture` skill, without the repeated rules and following the "ask first" order. **Retired behaviour:** pressure-testing an idea outside a capture is no longer part of the method. The idea goes into `raw/` and gets questioned in Capture, and an open question in the wiki goes to Resolve. The changelog entry says so, for anyone who invoked `grill-requirements` directly.

**The name.** "Grilling" is not a Requirements Engineering term, and "grill me on this feature" sounds odd. The pass is what IREB calls elicitation: asking the stakeholder until the requirements are precise. With the skill gone, the step gets a plain name. Candidates: *clarifying questions*, *elicitation round*. The source template's section "Decisions while grilling" and `AGENTS.md`'s "Grill before capture" follow the new name. Wiki pages that mention a past "grilling round" stay as they are.

### Migration

Two commits, so each can be reviewed on its own, and no stubs:

1. **Move.** A complete move that leaves every loop working. Move each workflow file unchanged into its skill folder and write the missing skills, all with the prefix `sys42-`. `new-project` is renamed to `sys42-new-project`. Move the questioning pass from `grill-requirements` into the `sys42-capture` skill, point Capture's gate and every other caller there, and update the skill contract test. Then delete `_system/workflows/`, `requirements-wiki` and `grill-requirements` with their links in `.claude/skills/`, and add the links for the new skills.
2. **Consolidate.** Remove the duplicated rules, add the delivery-drift sentence to `AGENTS.md` and make its two Issue rules consistent, and rename the questioning step.

In the same change:

- **Live references only.** Update the references in instructions, links, docs, tests and metamodel fields: skills, `AGENTS.md`, docs, wiki pages such as ACT-001 and ACT-002, `wiki.yaml`, `new-project.sh`. The `derived-from:` field of two metamodel rules ([rule.same-slug-same-concept](../_system/metamodel/rules/rule.same-slug-same-concept.md), [rule.related-reciprocal](../_system/metamodel/rules/rule.related-reciprocal.md)) names `relations.md` and moves to the new file. Source originals in `raw/ingested/` and historical mentions stay as they are.
- **Skill contract test.** `test_skill_contract.py` checks that a doc names `grill-requirements`, and it scans `_system/workflows/`. It must scan the skills' reference files instead, so moving instructions out of `SKILL.md` does not shrink what it checks.
- **Changelog** entry for the new skill list. [DR-037](../wiki/decisions/DR-037-agents-md-and-agents-skills-as-canonical-locations.md) stays as it is: its decision (skills canonical in `.agents/skills/`, links for Claude Code) still holds. Only its list of skills and the workflows in its confirmation change, and the changelog records that.

**Derived projects: a one-time cleanup.** The method sync does not remove what meta retires. It merges `.agents/skills/` and keeps every skill it does not know, and it skips a folder such as `_system/workflows/` that no longer exists in meta. The vendored `grilling` skill shows the effect: meta removed it in October (DR-037), but systems42-dashboard and isaqb-atrium still carry it. With only these two derived projects, I clean them up by hand after their sync. First I check the retired paths for local changes and keep anything worth keeping, and I search the project's own docs, wiki pages and configuration for links to workflow paths, which the sync cannot fix. Then I delete `_system/workflows/`, `requirements-wiki`, `grill-requirements`, `grilling` and the old skills without prefix (`capture`, `implement`, `new-project`, `recover`), with their links in `.claude/skills/`. Both are cleaned up before either is harvested again, so a harvest cannot bring the retired skills back into meta. Teaching the sync to retire paths (one list used by sync, its safety check and harvest) stays a known limitation until more projects exist.

## Evidence

**Skill libraries.** Most keep the procedure in the skill folder:

| Library | Where the procedure lives |
|---|---|
| [anthropics/skills](https://github.com/anthropics/skills), [obra/superpowers](https://github.com/obra/superpowers), [mattpocock/skills](https://github.com/mattpocock/skills) | In the skill, extra files in the same folder. superpowers deprecated its slash commands, which only pointed to skills, in March 2026. mattpocock: shared material belongs to one skill, others invoke it ([invocation.md](https://github.com/mattpocock/skills/blob/main/.agents/invocation.md)). |
| [BMAD](https://github.com/bmad-code-org/BMAD-METHOD) | In the skill folder: thin `SKILL.md`, `workflow.md`, step files. |
| [OpenSpec](https://github.com/Fission-AI/OpenSpec), [spec-kit](https://github.com/github/spec-kit) | Generated from one source into skills for many harnesses. |
| [GSD](https://github.com/gsd-build/get-shit-done) | Split like ours, because 67 commands share 88 workflows. On Codex this once left all commands invisible ([changeset 3562](https://github.com/gsd-build/get-shit-done/blob/main/.changeset/3562-codex-install-skill-surface.md)). |

**Vendors and specification.** Anthropic and the [Agent Skills specification](https://agentskills.io/specification) recommend keeping the `SKILL.md` under about 500 lines and putting more into files in the skill folder, linked one level deep ([best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)). Claude Code merged its custom commands into skills ([docs](https://code.claude.com/docs/en/skills)). Other repositories removed command copies of their skills because the copies drifted apart ([vincy-cheng/skills#44](https://github.com/vincy-cheng/skills/pull/44)).

**Harnesses.** Almost every active harness reads Agent Skills from `.agents/skills/`: Codex, GitHub Copilot, Gemini CLI, Cursor, OpenCode, Kilo Code, Cline, Goose, OpenHands, Qwen Code, Crush, Zed, Pi, OpenClaw, Kiro and, from Europe, Mistral Vibe ([docs](https://docs.mistral.ai/vibe/code/cli/skills)). Exceptions: Claude Code (`.claude/skills/`), JetBrains Junie (`.junie/skills/`), Aider (no skills). Roo Code was shut down in May 2026. A community table lists about 80 agents ([vercel-labs/skills](https://github.com/vercel-labs/skills/blob/main/docs/agents.md)).

**Alternatives that did not win.** Windsurf workflows ("Migrate your workflows to skills", [docs](https://docs.devin.ai/desktop/cascade/workflows)), Copilot prompt files ([docs](https://code.visualstudio.com/docs/copilot/customization/prompt-files)) and OpenHands microagents ([docs](https://docs.openhands.dev/overview/skills)) now point to skills. MCP prompts ([spec](https://modelcontextprotocol.io/specification/2025-06-18/server/prompts)) would be the most harness-independent on paper, but every procedure would need an MCP server, and clients need not show prompts at all.

## Why not a decision record

A decision record must pass three tests ([MADR](../_system/anchors/MADR.md)). This one is cross-cutting and a real choice, but not expensive to reverse: a procedure can move back into its own file at any time. A changelog entry is enough.
