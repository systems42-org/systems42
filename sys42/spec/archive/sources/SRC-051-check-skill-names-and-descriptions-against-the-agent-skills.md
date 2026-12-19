---
id: SRC-051
type: source
title: Check skill names and descriptions against the Agent Skills spec
status: captured
created: 2026-12-12
updated: 2026-12-12
tags: [source]
source-type: document
origin: archive/captured/check-skill-names-and-descriptions.md
captured: 2026-12-12
sha256: 87f70ddf7aeacf16b90ca925e637a33646eb9281d071564fee1ba3eaa62ac3e8
captured-pages: ["[[FR-056-keep-every-skill-loadable-by-its-harness]]"]
---

# Check skill names and descriptions against the Agent Skills spec

[meta#202](https://github.com/systems42-org/systems42/issues/202): the Agent Skills spec limits a skill's name and description, a harness that enforces it skips a skill that breaks it, and `make test` should check it.

## Closing round
No question arose from writing the pages.

## Decisions in the opening round
- The source becomes one story under [[FR-040-evolve-the-method]], not a constraint.
- The story also requires the spec's limit of 64 characters on a skill's name, which the source does not ask for.
- The story has priority Should.
