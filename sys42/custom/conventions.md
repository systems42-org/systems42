# Systems42 conventions

## Skill retrospectives

Offer one optional retrospective when the whole user-requested Systems42
skill run is complete and its result has been committed. If the workflow or
the user's request calls for a push or pull request, wait until the push has
succeeded or the pull request has been opened, as applicable. While any
required approval or delivery step is pending, report progress and wait.

This applies to Recover and Report as well. Omit the invitation for runs that
end without a commit, such as reports delivered only in chat. If several
skills participated in a completed run, name them all in the one invitation.

If the human declines, end the retrospective there. If they accept, review
what happened together, including what a skill missed or what the human had
to correct.
When the review identifies a concrete improvement, prepare an issue draft
that names the skill, describes the observed behavior, and proposes a change.
Show the draft to the human and get approval before filing it.

## Headless trial after a skill change

When a run changes a skill, or a rule an agent must follow before it acts,
suggest a headless trial with a weaker model before the pull request, for
example Claude Haiku, Codex Luna or Mistral Large. It is a suggestion, not a
gate: the human may decline.

For Bootstrap and Capture, suggest `make trial CANDIDATE=<branch> REPS=5`
([maintainer/model-trials](../../maintainer/model-trials/README.md)). It
compares the branch with `main` on Mistral Vibe, Codex and Claude Code, those
that are installed, and reports a pass rate per check. Put its table in the pull request. Its prompts name the skill,
so it checks what the skill does, not whether a request in the user's words
starts it. For that, and for other skills, run the trial by hand:

- Run it in a separate clone without a remote.
- Ask as a user would, in more than one wording, without naming the skill.
- One pass proves little: repeat the request about five times.
- Judge what the agent did (files, commits), not what it says it did.
- After a change to the wording, run the trial again.
- Name the model and the pass rate in the pull request.
