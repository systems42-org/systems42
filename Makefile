# Maintainer targets of the Systems42 meta repository. new-project.sh never
# ships this file: a project wiki has no Makefile of its own (DR-049).
# They wrap sys42/method/scripts/new-project.sh; see its header and the
# sys42-new-project skill. `make dashboard` and `make down` only call
# ./sys42/dashboard.sh, the documented way to start and stop the dashboard in
# every wiki; its other commands (logs, update, uv) get no target here (#205).

.DEFAULT_GOAL := help
SCRIPTS := sys42/method/scripts

# sync, lint and test need Python 3.12 and PyYAML. With uv on the PATH, uv
# supplies both, also to the python3 that new-project.sh and the scripts under
# test start themselves. Without uv, the python3 on the PATH must have them.
# `make lint UV=` skips uv.
UV ?= $(if $(shell command -v uv 2>/dev/null),uv run --no-project --python 3.12 --with pyyaml,)

.PHONY: help dashboard down new sync harvest test lint trial

help:
	@echo "make dashboard start the dashboard release this wiki names (Docker or Podman), opens your browser"
	@echo "make down     stop the dashboard that 'make dashboard' started"
	@echo "make new TARGET=../foo NAME=\"Foo Shop\" [TAGLINE=\"...\"] [LANGUAGE=de]"
	@echo "              create a fresh wiki beside this one: method files, no content"
	@echo "make sync TARGET=../foo [FORCE=1]"
	@echo "              refresh the method files in a wiki created with 'make new'"
	@echo "              (refuses uncommitted changes to them there; FORCE=1 overwrites)"
	@echo "make harvest TARGET=../foo [OUT=file.patch]"
	@echo "              bring method changes made in that wiki back here as a patch to review"
	@echo "make lint     check templates, wiki folders and anchors against the metamodel"
	@echo "make test     run the maintainer tests"
	@echo "make trial [BASE=origin/main] [CANDIDATE=HEAD] [AGENTS=vibe,codex,claude (those installed)] [SCENARIOS=bootstrap,capture] [REPS=3]"
	@echo "              run the skills headless with real models on two revisions and report (maintainer/model-trials)"
	@echo "              sync, lint and test take Python 3.12 and PyYAML from uv when it is installed;"
	@echo "              without uv, or with UV= on the command line, python3 must have PyYAML"

dashboard:
	./sys42/dashboard.sh

down:
	./sys42/dashboard.sh down

new:
	@test -n "$(TARGET)" || { echo "usage: make new TARGET=<dir> NAME=\"<System>\" [TAGLINE=\"<line>\"] [LANGUAGE=<code>]"; exit 2; }
	@test -n "$(NAME)"   || { echo "usage: make new TARGET=<dir> NAME=\"<System>\" [TAGLINE=\"<line>\"] [LANGUAGE=<code>]"; exit 2; }
	./$(SCRIPTS)/new-project.sh new "$(TARGET)" --name "$(NAME)" --tagline "$(TAGLINE)" --language "$(or $(LANGUAGE),en)"

sync:
	@test -n "$(TARGET)" || { echo "usage: make sync TARGET=<dir> [FORCE=1]"; exit 2; }
	$(UV) ./$(SCRIPTS)/new-project.sh sync "$(TARGET)" $(if $(FORCE),--force,)

harvest:
	@test -n "$(TARGET)" || { echo "usage: make harvest TARGET=<dir> [OUT=<patch-file>]"; exit 2; }
	./$(SCRIPTS)/new-project.sh harvest "$(TARGET)" $(if $(OUT),--out "$(OUT)",)

lint:
	$(UV) python3 $(SCRIPTS)/metamodel-lint.py

test:
	for t in maintainer/tests/test_*.py; do $(UV) python3 "$$t" || exit 1; done
	$(UV) bash maintainer/test-new-project.sh

# make trial: the revisions, agents and scenarios to compare (maintainer/model-trials/README.md)
BASE ?= origin/main
CANDIDATE ?= HEAD
AGENTS ?=
SCENARIOS ?= bootstrap,capture
REPS ?= 3

trial:
	$(UV) python3 maintainer/model-trials/trial.py --base "$(BASE)" --candidate "$(CANDIDATE)" \
	  $(if $(AGENTS),--agents "$(AGENTS)",) --scenarios "$(SCENARIOS)" --reps "$(REPS)" \
	  $(if $(LAB),--lab "$(LAB)",) $(if $(OUT),--out "$(OUT)",)
