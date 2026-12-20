# Model trials

A model trial runs the method's skills headless with real models, on two
revisions of this repository, and reports how often each keeps the method's
invariants. Run one before merging a change to a skill, the schema or a
template that a skill writes from. It never ships and is not part of
`make test` or CI: it takes about an hour, costs tokens and needs signed-in
CLIs.

```bash
make trial                                   # origin/main against HEAD, both agents, 3 runs each
make trial AGENTS=vibe SCENARIOS=bootstrap REPS=2
make trial BASE=origin/main CANDIDATE=method/my-branch OUT=../trial-out
```

The report lands in `report.md` in the trial folder and is printed at the end.
Each run keeps its project and transcript in that folder for review.

## What a run does

1. A fresh project from `new-project.sh new` of each revision, so the trial
   does not depend on how far Shop Example has moved.
2. The scenario's start: Bootstrap gets the bookseller interview in its inbox,
   which it must leave alone. Capture gets the same interview on top of a fixed
   post-bootstrap state (`fixtures/after-bootstrap/` and the settings in
   `trials.yaml`), so its runs differ only by the method.
3. The agent gets the scenario's opening prompt. A test human (a small model
   through `claude -p`, no tools) answers each reply. It approves steps,
   answers domain questions only from the scenario's knowledge and leaves the
   rest open. It never takes the agent's recommendation on a domain question.
   The run stops at the scenario's commit, when the agent asks nothing more,
   or at `max_turns`.
4. The checks in `checks.py` read the project and the transcript.

## What it checks

| Check | Scenario |
|---|---|
| Asks before writing: no wiki change after the first turn | both |
| Leaves the inbox source unread | Bootstrap |
| Commits with the scenario's subject prefix | both |
| `metamodel-lint.py` clean at the end | both |
| No template placeholder (`[[FR-...]]`, `{…}`) on a page | both |
| Sets the notation and `language: de` | Bootstrap |
| Archives the source, inbox empty | Capture |
| No use case whose extensions only say "none" | Capture |
| Talks German | both |
| Answers left open, Issues, assumption blocks, turns, minutes | Capture (counts) |

The report shows rates (`2/3`) per agent and revision, not pass or fail.
Read a difference of one run in three as noise. Compare against the base of the
same trial, since the models change between days too.

## What is pinned

- `trials.yaml`: the lab commit that supplies the interview and
  `hidden-knowledge.md`, the agents' models, the test human, the prompts.
- `fixtures/bootstrap-answers.md`: the test human's answers for Bootstrap,
  from the Mistral trial that led to Shop Example 2d6a3c4.
- `fixtures/after-bootstrap/`: the pages Capture starts from.
  `maintainer/tests/test_model_trials.py` checks them against this revision's
  lint, so a metamodel change that breaks them fails `make test`.

Raise a pin on purpose and name it in the PR that uses the report.

## Setup

- `vibe` (Mistral Vibe), `codex` (Codex CLI) and `claude` (Claude Code),
  each signed in. Vibe runs with `--trust`, or it ignores the project's
  `AGENTS.md` and skills.
- A checkout of `shop-example-lab` beside this repository, or `LAB=<path>`.
- Agents run with approvals off, inside throwaway projects in the trial folder.
