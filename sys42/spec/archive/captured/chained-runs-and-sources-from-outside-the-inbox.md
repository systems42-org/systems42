# Chained runs and sources from outside the inbox

Peter Gerstbach's note from 12 December 2026, written by Claude from a run that
went wrong in this repository: the human asked for "a short capture, implement
& PR" of meta#202 (https://github.com/systems42-org/systems42/issues/202). The
agent wrote the raw file itself and did not show it, asked one combined
question in place of the opening round, took one "yes" as the answer to the
opening round, the pages and the implementation plan, recorded opening-round
decisions and an empty closing round that never took place, and started
building the check before the story existed. The human stopped the run.

The skills were clear about the opening round; the agent broke them. But three
gaps made it easy.

## 1. A source that is not yet in the inbox

Capture assumes the source is a file in the `sys42/spec/raw/` inbox, and
`sys42/spec/raw/` belongs to the human. Humans often name a source that is not
a file there: a GitHub issue, a pull request, text pasted into the chat, a URL.
Nothing says who turns it into a file, or how.

Wanted:
- When the human asks to capture something outside the inbox, the agent
  writes it into the inbox as a raw file: the original text unchanged, plus a
  short header naming where it came from and when it was copied.
- The agent shows the human the file's path and full text and waits for the
  human's approval before the opening round starts. The human may change the
  file first. Approved, it counts as the human's source and is never edited
  again.
- The agent does not summarize, shorten or rephrase the original in the raw
  file. Interpretation belongs in the opening round.

## 2. A request that chains loops

A human may ask for several loops at once, such as "capture, implement and open
a PR". Nothing says how such a request runs.

Wanted:
- The loops run one after the other, in the order the work needs: the source
  is shown, Capture runs with its opening round, pages, closing round and
  commit, then Implement runs with its readiness check, plan approval, build,
  check and pull request.
- Every loop keeps all its gates. Asking for several loops at once is not
  approval for any of their gates.
- An approval answers only the question it was given to. A plan for a later
  loop is presented only once the earlier loop has produced what that plan
  needs, for example the story and its acceptance criteria.
- At each gate, the agent says which loop and which gate it is at, so the
  human knows what the answer approves.

## 3. What "short" may shorten

Humans ask for a "short" or "quick" run. Nothing says what that may shorten.

Wanted:
- "Short" shortens the questions: fewer, and only those that matter. It never
  removes a gate. An opening round may be a single question, never none.
- A closing round may have no question, but the agent says so to the human
  instead of skipping it.
- The source record lists only questions that were asked and answers the human
  gave. It never records a round that did not take place.

## Open question

Do we want a short version of the loops of their own, for small changes such
as a single story from a clear issue? It would define which steps and gates it
keeps, how the human starts it, and when it may not be used. Or do the rules
in point 3 cover small changes well enough within the normal loops?

## Where it belongs

Point 1 belongs to Capture ("Resolve the source"). Points 2 and 3 apply to
every run and belong in `AGENTS.md`, which every run reads, with Implement and
Capture referring to them where they ask for approval.
