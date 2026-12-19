# Agent instructions

<!-- sys42:begin (managed by Systems42; do not edit inside) -->
This repository holds a Systems42 specification wiki in `sys42/`. Before you
work on it, read `sys42/method/AGENTS.md`, the schema, and follow it. The
`sys42-` skills in `.agents/skills/` run its loops.
Never write a file into `sys42/spec/inbox/` before the human has approved its
text (Recover reports are exempt).
<!-- sys42:end -->

## Maintaining the method

This repository is also the source of the Systems42 method: what
`sys42/method/scripts/new-project.sh` ships to other projects. Its own tooling,
which never ships, sits in `maintainer/` (tests, design notes) and the
`Makefile` (`make test`, `make new|sync|harvest TARGET=<dir>`). A change to the
method, the skills or this file goes through a pull request.
