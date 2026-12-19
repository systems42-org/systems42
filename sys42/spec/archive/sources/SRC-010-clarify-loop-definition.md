---
id: SRC-010
type: source
title: Clarify — the third loop
status: captured
created: 2026-10-16
updated: 2026-12-04
tags: [source]
source-type: document
origin: archive/captured/Clarify - the third loop.md
captured: 2026-10-16
sha256: f10779718f9403c068b273af3fad2e4bb7e3efea0fcdb9bd253bfb39edbf0540
captured-pages: ["[[DT-020-resolve]]", "[[ACT-003-resolve]]", "[[FR-028-resolve-open-issues-with-the-ai]]", "[[ISS-008-clarify-loop-is-referenced-but-undefined]]", "[[DT-003-capture]]", "[[DT-004-inspect]]", "[[ACT-001-capture]]", "[[ACT-002-inspect]]"]
---

# Clarify — the third loop

Dictated definition of Systems42's third loop, Clarify: humans pick an Issue from the dashboard, discuss it with the AI, and have the spec (or its rules) updated with the findings.

## Decisions while grilling

Decided by the human on 2026-12-04, in the rework of FR-028 ([meta#161](https://github.com/systems42-org/systems42/issues/161)):

1. An Issue can concern requirements, architecture, business or other content. FR-028 says "the pages or notes it concerns", not "the spec".
2. An Issue can be resolved in part. It then says what is settled and what is left, and its status is `in-progress`.
3. `wontfix` needs the decision that the Issue will not be acted on, now or later. Not acting now leaves the Issue's status as it is.
4. FR-028 does not name the dashboard. The human picks from the list of open Issues.
5. The priority of FR-028 is Should.
