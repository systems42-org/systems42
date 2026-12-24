# Model trials

A model trial runs the method's skills headless with real models, on two
revisions of this repository, and reports how often each keeps the method's
invariants. Run one before merging a change to a skill, the schema or a
template that a skill writes from. It never ships and is not part of
`make test` or CI: it takes about an hour, costs tokens and needs signed-in
CLIs.

```bash
make trial                                   # origin/main against HEAD, every installed agent, 3 runs each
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
3. The agent gets the scenario's opening prompt. A test human (Claude Sonnet
   through `claude -p`, no tools) answers each reply. It approves steps,
   answers domain questions only from the scenario's knowledge and leaves the
   rest open. It never takes the agent's recommendation on a domain question.
   A self-check before the runs stops the trial if it answers an open
   question or leaves an answered one open, as Haiku did.
   If the agent ends its turn without a question and has committed nothing,
   the trial answers „Bitte mach weiter.“ Codex works in small steps and often
   ends a Capture turn with such a status report.
   The run stops at the scenario's commit, when three reminders in a row
   change no file, or at `max_turns`.
   A Vibe run stops with an error if another model than the one in
   `trials.yaml` answered.
4. The checks in `checks.py` read the project and the transcript.

## What it checks

| Check | Scenario |
|---|---|
| Asks before writing: no wiki change in the first turn, then an answer from the test human | both |
| Leaves the inbox source unread | Bootstrap |
| Commits with the scenario's subject prefix | both |
| `metamodel-lint.py` clean at the end | both |
| No template placeholder (`[[FR-...]]`, `{…}`) on a page | both |
| Sets the notation and the language the answers ask for (`expect` in `trials.yaml`) | Bootstrap |
| Archives the source with its text unchanged, inbox empty | Capture |
| No use case whose extensions only say "none" | Capture |
| Talks German | both |
| Answers left open, Issues, assumption blocks | Capture (counts) |
| Turns, reminders to go on, minutes | both (counts) |

The report shows rates (`2/3`) per agent and revision, not pass or fail.
Its first row counts all runs. Every other row counts only the runs that ended
without an error (a CLI failure, a timeout, a cancel), so read them together.
A run stopped at its turn limit or by the test human counts and fails the
commit check.
Read a difference of one run in three as noise. Compare against the base of the
same trial, since the models change between days too.

## What it costs

The report gives tokens per cell and in total, and for Claude Code the cost
it reports. The smoke runs of 2026-12-20, one run per agent and revision
(Codex and Vibe with Haiku as the test human, Claude Code with Sonnet), used
per run:

| Scenario | Agent | Turns | Input tokens | of which cached | Output tokens | Minutes | USD |
|---|---|---|---|---|---|---|---|
| Bootstrap | Codex (Terra, medium) | 2 | 0.3 M | 91 % | 3 k | 1.6 | 0.06 |
| Bootstrap | Vibe (Mistral 5 Flash) | 2 | 0.5 M | 89 % | 7 k | 1.6 | – |
| Bootstrap | Claude Code (Sonnet 5.5) | 2 | 0.35–0.38 M | 89 % | 4–5 k | 0.6 | 0.25 |
| Capture | Codex (Terra, medium) | 9–10 | 2.5–3.3 M | 93 % | 24–26 k | 5 | 0.4–0.5 |
| Capture | Vibe (Mistral 5 Flash) | 14 | 2.0–2.6 M | 95 % | 28–30 k | 8 | – |
| Capture | Claude Code (Sonnet 5.5) | 5–8 | 1.3 M | 94 % | 26–29 k | 3.6 | 0.7 |

The USD column applies the API list prices of December 2026 per million
tokens (input / cached input / output): Terra 1 / 0.05 / 5, Sonnet 5.5
2 / 0.10 / 10, and 4 for the one-hour cache writes Claude Code uses. The Vibe
runs were meant for Mistral Large 4 but ran on Vibe's default model, so they
say nothing about Large, which the trial uses now (0.70 / 0.07 / 2.10). On a
subscription the CLIs bill differently. Claude Code's own figure covers the
whole resumed session, so the report takes it from the last turn.

A default trial with all three agents (both scenarios, two revisions, 3 runs
each, 36 runs) thus takes about 45 M input tokens, 3 M of them uncached, and
0.5 M output tokens, in roughly an hour with 4 runs at a time: about 3 USD
for Codex and 6 USD for Claude Code at list prices, plus Vibe. The test
human adds about 1.3 US cents per answer, about 4 USD per default trial.
Most of the input is the agent rereading its growing context each turn, so
Capture costs scale with its turns.

## What is pinned

- `trials.yaml`: the lab commit that supplies the interview and
  `hidden-knowledge.md`, the agents' models, the test human, the prompts.
- `fixtures/bootstrap-answers.md`: the test human's answers for Bootstrap,
  from the Mistral trial that led to Shop Example 2d6a3c4.
- `fixtures/capture-answers.md`: which use cases Capture creates, if the agent
  asks. The lab's answers do not say, so the test human sometimes agreed and
  sometimes left it open, and some runs wrote no use case at all.
- `fixtures/after-bootstrap/`: the pages Capture starts from.
  `maintainer/tests/test_model_trials.py` checks them against this revision's
  lint, so a metamodel change that breaks them fails `make test`.

Raise a pin on purpose and name it in the PR that uses the report.

## Setup

- The agents under test: `vibe` (Mistral Vibe), `codex` (Codex CLI) and
  `claude` (Claude Code), each signed in. Without `AGENTS=`, the trial runs
  every agent whose CLI is installed and names the others in the report; an
  agent named in `AGENTS=` must be installed, or the trial stops before it
  starts. Vibe runs with `--trust`, or it ignores the project's `AGENTS.md`
  and skills. Claude Code runs with the project's settings only
  (`--setting-sources project,local`, no MCP servers), so your own hooks,
  permissions and `~/.claude/CLAUDE.md` stay out of the run.
- `claude` (Claude Code) for the test human, also when it is not under test.
- A checkout of `shop-example-lab` beside this repository, or `LAB=<path>`.
- Agents run with approvals off (Claude Code with `bypassPermissions`),
  Codex also without its sandbox, so they can
  commit. They work in throwaway projects in the trial folder, but they can
  read and write anything your user account can, this checkout, the other
  runs and the test human's knowledge included. Run only revisions you trust,
  ideally under an account set aside for it.
- Ctrl-C or SIGTERM starts no new run, and running runs stop after their
  current turn. The trial removes its worktrees and writes no report.
