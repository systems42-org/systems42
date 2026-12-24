#!/usr/bin/env bash
#
# Smoke test for new-project.sh (DR-031). Plain bash asserts, no runner.
#
#   maintainer/test-new-project.sh
#
# Creates a fresh project in a temp dir, checks that only the product shipped
# (no wiki pages, no raw sources, no project identity), then plants project
# content, syncs, and checks the project content survived while method files
# were refreshed.
#
set -uo pipefail   # no -e: a failing [ ] must reach check(), not abort the run

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SRC_ROOT="$(cd "$HERE/.." && pwd)"
SCRIPT="$SRC_ROOT/sys42/method/scripts/new-project.sh"

TMP="$(mktemp -d "${TMPDIR:-/tmp}/new-project-test.XXXXXX")"
trap '[ -n "${KEEP_TMP:-}" ] || rm -rf "$TMP"' EXIT
TARGET="$TMP/foo-shop"

failures=0
check() {  # check <condition-exit-code> <message>
  if [ "$1" -eq 0 ]; then echo "  ok   $2"; else echo "  FAIL $2"; failures=$((failures + 1)); fi
}
# Portable "directory holds nothing but .gitkeep".
only_gitkeep() { [ -z "$(find "$1" -mindepth 1 ! -name .gitkeep -print -quit)" ]; }

# The launcher comes from the dashboard release a project pins (meta#132):
# serve a stand-in for the pinned release from files, so no test needs GitHub.
PIN="$(sed -n 's/^dashboard_version:[[:space:]]*"\{0,1\}\([^"#[:space:]]*\).*/\1/p' "$SRC_ROOT/sys42/sys42.yaml" | head -n 1)"
mkdir -p "$TMP/launchers/v$PIN"
printf '#!/usr/bin/env bash\n# launcher of dashboard %s\n' "$PIN" > "$TMP/launchers/v$PIN/dashboard.sh"
export DASH_LAUNCHER_URL="file://$TMP/launchers/v%s/dashboard.sh"

echo "== new"
cp "$SRC_ROOT/sys42/sys42.yaml" "$TMP/src-wiki.yaml"
"$SCRIPT" new "$TARGET" --name "Foo Shop" --tagline "Buy foo, fast." >"$TMP/new.out" 2>&1 \
  || { cat "$TMP/new.out"; echo "new-project.sh new failed"; exit 1; }

# product shipped
for p in AGENTS.md CLAUDE.md README.md CHANGELOG.md sys42/dashboard.sh .gitignore sys42/method/README.md sys42/method/writing-style.md \
         sys42/method/templates/en/template.goal.md sys42/method/metamodel/types/type.goal.md sys42/method/anchors/req42.md \
         sys42/method/scripts/new-project.sh .agents/skills/sys42-capture/SKILL.md \
         .agents/skills/sys42-capture/opening-round.md .agents/skills/sys42-inspect/relations.md \
         .agents/skills/sys42-bootstrap/SKILL.md .agents/skills/sys42-new-project/SKILL.md \
         .claude/skills/sys42-capture/SKILL.md .claude/skills/sys42-capture/opening-round.md sys42/method/docs/GETTING-STARTED.md sys42/method/docs/patterns/README.md \
         sys42/.obsidian/app.json; do
  [ -e "$TARGET/$p" ]; check $? "ships $p"
done
[ ! -e "$TARGET/sys42/method/workflows" ]; check $? "new ships no sys42/method/workflows/ (meta#191)"
cmp -s "$SRC_ROOT/CLAUDE.md" "$TARGET/CLAUDE.md"; check $? "CLAUDE.md is byte-identical to the source"
cmp -s "$SRC_ROOT/sys42/method/writing-style.md" "$TARGET/sys42/method/writing-style.md"; check $? "writing style is byte-identical to the source"
cmp -s "$SRC_ROOT/sys42/method/docs/STARTER-README.md" "$TARGET/README.md"
check $? "new starts the project's README from the starter template"
grep -q '^## \[Unreleased\]$' "$TARGET/CHANGELOG.md" && grep -q 'Foo Shop' "$TARGET/CHANGELOG.md" \
  && [ "$(grep -c '^## ' "$TARGET/CHANGELOG.md")" -eq 1 ]
check $? "new writes a fresh CHANGELOG.md, not the source's history (meta#141)"
# the method's attribution, as arc42's "About arc42"; the source's own licence files stay there
cmp -s "$SRC_ROOT/sys42/method/ABOUT-SYSTEMS42.md" "$TARGET/sys42/method/ABOUT-SYSTEMS42.md"; check $? "new writes sys42/method/ABOUT-SYSTEMS42.md"
cmp -s "$SRC_ROOT/sys42/method/LICENSE" "$TARGET/sys42/method/LICENSE"; check $? "new writes sys42/method/LICENSE (DR-056)"
[ ! -e "$TARGET/LICENSE" ] && [ ! -e "$TARGET/LICENSE-MIT" ] && [ ! -e "$TARGET/LICENSE-CC-BY-SA-4.0" ]
check $? "new writes no licence file at the project's root"
# Skills live once in .agents/skills; Claude Code reaches each through a link (DR-037).
for s in "$SRC_ROOT"/.agents/skills/*/; do
  s="$(basename "$s")"
  [ ! -L "$TARGET/.claude/skills/$s" ] && diff -qr "$TARGET/.claude/skills/$s" "$TARGET/.agents/skills/$s"
  check $? ".claude/skills/$s matches .agents/skills/$s"
done
[ -x "$TARGET/sys42/dashboard.sh" ]; check $? "dashboard.sh stays executable"
cmp -s "$TMP/launchers/v$PIN/dashboard.sh" "$TARGET/sys42/dashboard.sh"; check $? "new installs the launcher of the pinned dashboard release (meta#132)"
cmp -s "$SRC_ROOT/.gitignore" "$TARGET/.gitignore"; check $? "new starts the project's .gitignore as a copy"
[ ! -e "$TARGET/Makefile" ] && [ ! -e "$TARGET/meta.mk" ]; check $? "new ships no Makefile (DR-049)"
cmp -s "$SRC_ROOT/sys42/method/AGENTS.md" "$TARGET/sys42/method/AGENTS.md"; check $? "the schema ships as sys42/method/AGENTS.md"
grep -q 'sys42:begin' "$TARGET/AGENTS.md" && grep -q 'sys42/method/AGENTS.md' "$TARGET/AGENTS.md" && grep -q 'before the human has approved' "$TARGET/AGENTS.md" && ! grep -q "Maintaining the method" "$TARGET/AGENTS.md"
check $? "new writes a root AGENTS.md with only the Systems42 block"
sys42_block() { sed -n '/^<!-- sys42:begin/,/^<!-- sys42:end -->/p' "$1"; }
[ -n "$(sys42_block "$SRC_ROOT/AGENTS.md")" ] && [ "$(sys42_block "$TARGET/AGENTS.md")" = "$(sys42_block "$SRC_ROOT/AGENTS.md")" ]
check $? "the Systems42 block in AGENTS.md is the one of the source repository"
[ ! -e "$TARGET/sys42/method/adr" ]; check $? "no sys42/method/adr/ (decisions are wiki content, DR-034)"
[ -d "$TARGET/sys42/spec/wiki/decisions" ] && only_gitkeep "$TARGET/sys42/spec/wiki/decisions"; check $? "sys42/spec/wiki/decisions exists and is empty"
[ -e "$TARGET/sys42/method/templates/en/template.decision-record.md" ]; check $? "ships the decision-record template"
[ -e "$TARGET/sys42/method/templates/en/template.resource.md" ] && grep -q '^## Resources$' "$TARGET/sys42/spec/index.md"
check $? "new ships the resource template and an empty index section for resources"
[ ! -e "$TARGET/_templates" ]; check $? "ships no _templates/ (DR-044)"
[ -e "$TARGET/sys42/method/anchors/madr.md" ]; check $? "ships the MADR anchor"
# Shipped Markdown states its rules in place and links no decision of this
# repository (DR-034): a [[DR- link would dangle or hit the project's own DR.
[ -z "$(grep -rlE '\[\[(DR-[0-9]{3}|ADR-[0-9]{4}|00[0-9]{2}-)' --include='*.md' "$TARGET" --exclude-dir=wiki --exclude-dir=.git --exclude=decision-record.md)" ]
check $? "no shipped Markdown links a decision record"

# project content NOT shipped
[ ! -e "$TARGET/maintainer" ]; check $? "maintainer tooling and notes are not shipped"
[ ! -e "$TARGET/sys42/.obsidian/workspace.json" ]; check $? "Obsidian workspace state not shipped"
[ ! -e "$TARGET/sys42/.obsidian/themes" ] && ! grep -q cssTheme "$TARGET/sys42/.obsidian/appearance.json"
check $? "ships no Obsidian theme and selects none (systems42#255)"
[ ! -e "$TARGET/sys42/method/apps" ]; check $? "no dashboard code shipped (the launcher pulls a release)"
grep -q '^dashboard_version: "[0-9]' "$TARGET/sys42/sys42.yaml"; check $? "wiki.yaml names the dashboard release"
grep -qF '`./sys42/dashboard.sh update` names the newest' "$TARGET/sys42/sys42.yaml"; check $? "wiki.yaml keeps its comment as written (no command run)"
cmp -s "$TMP/src-wiki.yaml" "$SRC_ROOT/sys42/sys42.yaml"; check $? "new leaves the source repository's wiki.yaml alone"
[ -z "$(find "$TARGET" -name __pycache__ -print -quit)" ]; check $? "no __pycache__ shipped"
for d in $(cd "$SRC_ROOT/sys42/spec/wiki" && ls -d */); do
  d="${d%/}"
  [ -d "$TARGET/sys42/spec/wiki/$d" ] && only_gitkeep "$TARGET/sys42/spec/wiki/$d"; check $? "sys42/spec/wiki/$d exists and is empty"
done
[ -d "$TARGET/sys42/spec/archive/captured" ] && only_gitkeep "$TARGET/sys42/spec/archive/captured"; check $? "sys42/spec/archive/captured exists and is empty"
[ -d "$TARGET/sys42/spec/archive/sources" ]  && only_gitkeep "$TARGET/sys42/spec/archive/sources";  check $? "sys42/spec/archive/sources exists and is empty"
[ -d "$TARGET/sys42/spec/inbox" ] && only_gitkeep "$TARGET/sys42/spec/inbox"; check $? "sys42/spec/inbox/ exists and is empty"
[ ! -e "$TARGET/sys42/spec/raw" ]; check $? "a new project has no sys42/spec/raw/ (DR-054)"
[ "$(ls -A "$TARGET/sys42/custom/stereotypes")" = "README.md" ] && [ "$(ls -A "$TARGET/sys42/custom/templates")" = "README.md" ]
check $? "sys42/custom/stereotypes and sys42/custom/templates ship only their READMEs"
[ ! -e "$TARGET/sys42/custom/conventions.md" ]; check $? "new ships no sys42/custom/conventions.md (meta#142)"
[ ! -e "$TARGET/sys42/method/notations" ]; check $? "no sys42/method/notations in a new project (meta#96)"
[ -z "$(grep -rl -E '\[\[(GOAL|STK|GLO|SRC|ISS|FR|QR|CON|CTX|EIF|DM|AM|UC|DR)-[0-9]{3}' "$TARGET/sys42/spec/index.md" 2>/dev/null)" ]
check $? "index carries no page links from the source project"
[ ! -e "$TARGET/sys42/method/log.md" ]; check $? "no log.md in a new project (meta#95)"

# project identity reset
grep -q '^system_name: "Foo Shop"' "$TARGET/sys42/sys42.yaml"; check $? "wiki.yaml names the new system"
grep -q '^tagline: "Buy foo, fast."' "$TARGET/sys42/sys42.yaml"; check $? "wiki.yaml carries the tagline"
! grep -q 'Systems42' "$TARGET/sys42/sys42.yaml"; check $? "wiki.yaml no longer says Systems42"
grep -q '^language: "en" ' "$TARGET/sys42/sys42.yaml"; check $? "wiki.yaml names the project language, en by default (meta#65)"
"$SCRIPT" new "$TMP/de-shop" --name "De Shop" --language de --no-git >/dev/null 2>&1 \
  && grep -q '^language: "de" ' "$TMP/de-shop/sys42/sys42.yaml"
check $? "new --language de writes language: de"
"$SCRIPT" new "$TMP/no-shop" --name "No Shop" --language no --no-git >/dev/null 2>&1 \
  && python3 "$TMP/no-shop/sys42/method/scripts/metamodel-lint.py" >"$TMP/no-lint.out" 2>&1 && ! grep -q 'wiki.yaml' "$TMP/no-lint.out"
check $? "new --language no writes Norwegian as a string the lint accepts"
for bad in german zz; do
  ! "$SCRIPT" new "$TMP/bad-lang" --name "Bad" --language "$bad" --no-git >/dev/null 2>&1 && [ ! -e "$TMP/bad-lang" ]
  check $? "new refuses --language $bad, which is no ISO 639-1 code, before creating anything"
done
[ ! -e "$TARGET/sys42/dashboard.yaml" ] && [ ! -e "$TARGET/sys42/method/dashboard.yaml" ]; check $? "new writes no dashboard.yaml (DR-049)"
for h in "Domain terms" Goals Stakeholders Context "External interfaces" Diagrams \
         "Functional requirements" "Quality requirements" Constraints "Building blocks" Decisions Issues Sources; do
  grep -q "^## $h\$" "$TARGET/sys42/spec/index.md"; check $? "index.md has heading '$h'"
done
! grep -q '^- \[' "$TARGET/sys42/spec/index.md"; check $? "index.md lists no entries"
! grep -q 'Architecture Decisions\|sys42/method/adr' "$TARGET/sys42/spec/index.md"; check $? "index no longer mentions ADRs"

# git
[ -d "$TARGET/.git" ]; check $? "git repository initialised"
[ "$(git -C "$TARGET" rev-list --count HEAD)" -eq 1 ]; check $? "exactly one initial commit"
[ -z "$(git -C "$TARGET" status --porcelain)" ]; check $? "working tree clean after initial commit"

echo "== new refuses a non-empty target"
! "$SCRIPT" new "$TARGET" --name "Again" >/dev/null 2>&1; check $? "refuses to overwrite an existing project"

echo "== sync"
MANIFEST="$TARGET/sys42/method/install-manifest.json"
printf '{"baseline": "v0.0.0-test"}\n' > "$TMP/manifest.before"
cp "$TMP/manifest.before" "$MANIFEST"
for option in '' --force; do
  args=(sync "$TARGET")
  [ -z "$option" ] || args+=("$option")
  ! "$SCRIPT" "${args[@]}" >"$TMP/kit-sync.out" 2>&1
  check $? "sync ${option:-without --force} refuses a Starter Kit project"
  grep -q 'Legacy sync cannot update Starter Kit projects' "$TMP/kit-sync.out" \
    && cmp -s "$MANIFEST" "$TMP/manifest.before"
  check $? "the refusal explains why and leaves the manifest intact"
done
rm -f "$MANIFEST"
mkdir -p "$TARGET/sys42/spec/wiki/goals"
echo "planted" > "$TARGET/sys42/spec/wiki/goals/GOAL-001-foo.md"
echo "project-specific edit" >> "$TARGET/CLAUDE.md"
echo "project-specific edit" >> "$TARGET/AGENTS.md"
# An outdated block, as a project synced before metamodel 9 has it: sync must bring it up to date.
sed -i.bak 's#sys42/spec/inbox/#sys42/spec/raw/#' "$TARGET/AGENTS.md" && rm "$TARGET/AGENTS.md.bak"
grep -q 'sys42/spec/raw/' "$TARGET/AGENTS.md"; check $? "the test project starts its sync with an outdated Systems42 block"
echo "project-specific edit" >> "$TARGET/sys42/method/writing-style.md"
echo "project's own README" > "$TARGET/README.md"
echo "project's own changelog" > "$TARGET/CHANGELOG.md"
echo ".env" >> "$TARGET/.gitignore"
echo "# edited by hand" >> "$TARGET/sys42/dashboard.sh"
# legacy Claude adapters: an old copy with a retired reference and an old symlink
rm -rf "$TARGET/.claude/skills/sys42-capture" && mkdir -p "$TARGET/.claude/skills/sys42-capture" \
  && echo "old copy" > "$TARGET/.claude/skills/sys42-capture/SKILL.md"
echo "obsolete reference" > "$TARGET/.claude/skills/sys42-capture/obsolete.md"
rm -rf "$TARGET/.claude/skills/sys42-bootstrap"
ln -s ../../.agents/skills/sys42-bootstrap "$TARGET/.claude/skills/sys42-bootstrap"
mkdir -p "$TARGET/sys42/spec/wiki/decisions"
printf -- '---\nid: DR-001\ntitle: "Own decision"\n---\n' > "$TARGET/sys42/spec/wiki/decisions/DR-001-own-decision.md"
mkdir -p "$TARGET/.claude/skills/own-skill" && echo "mine" > "$TARGET/.claude/skills/own-skill/SKILL.md"
mkdir -p "$TARGET/.agents/skills/own-agent-skill" && echo "mine" > "$TARGET/.agents/skills/own-agent-skill/SKILL.md"
cp "$TARGET/sys42/sys42.yaml" "$TMP/wiki.yaml.before"
# a project edit of the method's attribution note: sync restores the method's
printf '\nOwn line of the project.\n' >> "$TARGET/sys42/method/ABOUT-SYSTEMS42.md"
# a project-specific stereotype (FR-023, DR-044) with its template, and the project's conventions
echo "own rule" > "$TARGET/sys42/custom/conventions.md"
echo "mine" > "$TARGET/sys42/custom/stereotypes/stereotype.functional-requirement.theme-story.md"
mkdir -p "$TARGET/sys42/custom/templates/en" && echo "mine" > "$TARGET/sys42/custom/templates/en/template.functional-requirement.theme-story.md"
# a project from before the arc42 types (DR-040): their folders do not exist yet
rm -rf "$TARGET/sys42/spec/wiki/deployment-nodes" "$TARGET/sys42/spec/wiki/runtime-scenarios"
# a project from before R4 (Resources & Teams)
rm "$TARGET/sys42/spec/wiki/resources/.gitkeep" "$TARGET/sys42/method/metamodel/types/type.resource.md" \
  "$TARGET/sys42/method/metamodel/relations/relation.members.md" "$TARGET/sys42/method/templates/en/template.resource.md"
rmdir "$TARGET/sys42/spec/wiki/resources"
# a project from before diagrams (meta#102): no diagrams folder yet
rm -rf "$TARGET/sys42/spec/wiki/diagrams"
# uncommitted edits to product files: sync would destroy them, so it refuses
! "$SCRIPT" sync "$TARGET" >"$TMP/dirty-sync.out" 2>&1; check $? "sync refuses uncommitted changes to product files"
grep -q 'CLAUDE.md' "$TMP/dirty-sync.out" && grep -q -- '--force' "$TMP/dirty-sync.out" && grep -q 'harvest' "$TMP/dirty-sync.out"
check $? "the refusal names the dirty file, --force and harvest"
grep -q '^  sys42/dashboard.sh$' "$TMP/dirty-sync.out" && ! grep -q '^  AGENTS.md$' "$TMP/dirty-sync.out"
check $? "an edited launcher blocks sync, an edited root AGENTS.md does not (meta#132)"
grep -q 'project-specific edit' "$TARGET/CLAUDE.md"; check $? "the refused sync left the edit alone"
git -C "$TARGET" add -A && git -C "$TARGET" -c user.name=test -c user.email=test@example.invalid \
  commit -q -m "project edits"
"$SCRIPT" sync "$TARGET" >"$TMP/sync.out" 2>&1 || { cat "$TMP/sync.out"; echo "sync failed"; exit 1; }

[ "$(cat "$TARGET/sys42/spec/wiki/goals/GOAL-001-foo.md")" = "planted" ]; check $? "sync keeps wiki pages"
[ -e "$TARGET/sys42/spec/wiki/deployment-nodes/.gitkeep" ] && [ -e "$TARGET/sys42/spec/wiki/runtime-scenarios/.gitkeep" ]
check $? "sync creates the folders of content types added since"
[ -e "$TARGET/sys42/spec/wiki/resources/.gitkeep" ] && [ -e "$TARGET/sys42/method/metamodel/types/type.resource.md" ] \
  && [ -e "$TARGET/sys42/method/metamodel/relations/relation.members.md" ] \
  && [ -e "$TARGET/sys42/method/templates/en/template.resource.md" ]
check $? "sync adds the resource type, relation, template and empty folder"
[ -e "$TARGET/sys42/spec/wiki/diagrams/.gitkeep" ]; check $? "sync creates the diagrams folder (meta#102)"
cmp -s "$SRC_ROOT/CLAUDE.md" "$TARGET/CLAUDE.md"; check $? "sync refreshes CLAUDE.md from the source"
cmp -s "$SRC_ROOT/sys42/method/AGENTS.md" "$TARGET/sys42/method/AGENTS.md"; check $? "sync refreshes the schema from the source"
grep -q 'project-specific edit' "$TARGET/AGENTS.md" && grep -q 'sys42:begin' "$TARGET/AGENTS.md"
check $? "sync keeps the project's root AGENTS.md and its Systems42 block"
[ "$(sys42_block "$TARGET/AGENTS.md")" = "$(sys42_block "$SRC_ROOT/AGENTS.md")" ]
check $? "sync writes the Systems42 block of the source repository, not an older copy"
cmp -s "$SRC_ROOT/sys42/method/writing-style.md" "$TARGET/sys42/method/writing-style.md"; check $? "sync refreshes the writing style from the source"
cmp "$TARGET/.claude/skills/sys42-capture/SKILL.md" "$TARGET/.agents/skills/sys42-capture/SKILL.md"; check $? "sync refreshes an old Claude skill copy"
[ ! -e "$TARGET/.claude/skills/sys42-capture/obsolete.md" ]; check $? "sync removes retired files from generated copies"
[ ! -L "$TARGET/.claude/skills/sys42-bootstrap" ] && cmp "$TARGET/.claude/skills/sys42-bootstrap/SKILL.md" "$TARGET/.agents/skills/sys42-bootstrap/SKILL.md"
check $? "sync replaces the old Claude adapter symlink with a regular copy"
cmp -s "$TMP/wiki.yaml.before" "$TARGET/sys42/sys42.yaml"; check $? "sync leaves wiki.yaml alone"
[ "$(cat "$TARGET/sys42/custom/conventions.md")" = "own rule" ]; check $? "sync keeps sys42/custom/conventions.md (meta#142)"
[ "$(cat "$TARGET/README.md")" = "project's own README" ]; check $? "sync keeps the project's README (meta#141)"
[ "$(cat "$TARGET/CHANGELOG.md")" = "project's own changelog" ]; check $? "sync keeps the project's CHANGELOG.md (meta#141)"
grep -qx '.env' "$TARGET/.gitignore"; check $? "sync keeps the project's .gitignore (meta#132)"
[ ! -e "$TARGET/Makefile" ]; check $? "sync adds no Makefile (DR-049)"
cmp -s "$TMP/launchers/v$PIN/dashboard.sh" "$TARGET/sys42/dashboard.sh" && [ -x "$TARGET/sys42/dashboard.sh" ]
check $? "sync replaces dashboard.sh with the launcher of the pinned release (meta#132)"
cmp -s "$SRC_ROOT/sys42/method/ABOUT-SYSTEMS42.md" "$TARGET/sys42/method/ABOUT-SYSTEMS42.md"; check $? "sync restores the method's ABOUT-SYSTEMS42.md"
[ -e "$TARGET/sys42/spec/wiki/decisions/DR-001-own-decision.md" ]; check $? "sync keeps the project's own decision records"
[ ! -e "$TARGET/sys42/spec/wiki/decisions/DR-034-decisions-as-madr-records-in-the-wiki.md" ]; check $? "sync ships no decision record of this repository"
[ -e "$TARGET/.claude/skills/own-skill/SKILL.md" ]; check $? "sync keeps the project's own skills"
[ -e "$TARGET/.agents/skills/own-agent-skill/SKILL.md" ]; check $? "sync keeps the project's own .agents skills"
[ "$(cat "$TARGET/sys42/custom/stereotypes/stereotype.functional-requirement.theme-story.md")" = "mine" ] \
  && [ "$(cat "$TARGET/sys42/custom/templates/en/template.functional-requirement.theme-story.md")" = "mine" ]
check $? "sync never touches a project stereotype or its template"
cmp -s "$SRC_ROOT/sys42/custom/stereotypes/README.md" "$TARGET/sys42/custom/stereotypes/README.md" \
  && cmp -s "$SRC_ROOT/sys42/custom/templates/README.md" "$TARGET/sys42/custom/templates/README.md"
check $? "sync ships the READMEs to sys42/custom/stereotypes and sys42/custom/templates"

# a second sync right after the first changes nothing, so the first one's
# uncommitted result must not block it (openrsync lists unchanged files as transfers)
"$SCRIPT" sync "$TARGET" >"$TMP/sync-again.out" 2>&1; check $? "a second sync with nothing to change is not blocked"
commit_all() { git -C "$TARGET" add -A && git -C "$TARGET" -c user.name=test -c user.email=test@example.invalid \
  commit -q -m "$1"; }
commit_all "synced"
# an uncommitted file only the project has, in a mirrored folder: sync would delete it
echo "mine" > "$TARGET/sys42/method/templates/en/local-only.md"
! "$SCRIPT" sync "$TARGET" >"$TMP/sync-delete.out" 2>&1; check $? "sync refuses to delete an uncommitted file in a mirrored folder"
grep -q 'sys42/method/templates/en/local-only.md' "$TMP/sync-delete.out"; check $? "the refusal names the file it would delete"
[ -f "$TARGET/sys42/method/templates/en/local-only.md" ]; check $? "the refused sync left it in place"
rm "$TARGET/sys42/method/templates/en/local-only.md"
# Type conflicts, each committed in the project and then edited locally, so
# only the edited path itself shows in `git status`.
commit_t() { git -C "$TARGET" add -A && git -C "$TARGET" -c user.name=test -c user.email=test@example.invalid commit -q -m "$1"; }
# a file where the source has a folder: rsync replaces the file by the folder
rm -rf "$TARGET/sys42/method/docs/patterns" && echo "mine" > "$TARGET/sys42/method/docs/patterns" && commit_t "patterns as a file"
echo "edited" >> "$TARGET/sys42/method/docs/patterns"
! "$SCRIPT" sync "$TARGET" >"$TMP/sync-type1.out" 2>&1; check $? "sync refuses to replace an edited file by a folder"
grep -q '^  sys42/method/docs/patterns$' "$TMP/sync-type1.out" && grep -q 'edited' "$TARGET/sys42/method/docs/patterns"
check $? "the refusal names that file, which stays in place"
git -C "$TARGET" reset -q --hard HEAD~1
# a folder where the source has a file (merge folder, so no deletion pass covers it)
rm "$TARGET/sys42/method/docs/GETTING-STARTED.md" && mkdir "$TARGET/sys42/method/docs/GETTING-STARTED.md" \
  && echo "mine" > "$TARGET/sys42/method/docs/GETTING-STARTED.md/notes.md" && commit_t "a folder instead"
echo "edited" >> "$TARGET/sys42/method/docs/GETTING-STARTED.md/notes.md"
! "$SCRIPT" sync "$TARGET" >"$TMP/sync-type2.out" 2>&1; check $? "sync refuses to replace a folder holding an edited file by a file"
grep -q '^  sys42/method/docs/GETTING-STARTED.md/notes.md$' "$TMP/sync-type2.out" && grep -q 'edited' "$TARGET/sys42/method/docs/GETTING-STARTED.md/notes.md"
check $? "the refusal names the file inside, which stays in place"
git -C "$TARGET" reset -q --hard HEAD~1
# rsync -a copies the mode as well: an uncommitted chmod would be reset
chmod -x "$TARGET/sys42/method/scripts/metamodel-lint.py"
! "$SCRIPT" sync "$TARGET" >"$TMP/sync-mode.out" 2>&1; check $? "sync refuses to reset an uncommitted executable-bit change"
grep -q 'sys42/method/scripts/metamodel-lint.py' "$TMP/sync-mode.out" && [ ! -x "$TARGET/sys42/method/scripts/metamodel-lint.py" ]
check $? "the refusal names the file, whose mode stays as it was"
chmod +x "$TARGET/sys42/method/scripts/metamodel-lint.py"
"$SCRIPT" sync "$TARGET" >/dev/null 2>&1; check $? "sync runs again once the project is back to its committed state"
# a file git ignores, in a mirrored folder: git status hides it and git could not
# restore it, so sync must not delete it unasked (pattern in .git/info/exclude,
# so the project's .gitignore stays as committed)
echo '*.local.md' >> "$TARGET/.git/info/exclude"
echo "mine" > "$TARGET/sys42/method/templates/en/notes.local.md"
echo "mine" > "$TARGET/sys42/.obsidian/notes.local.md"
! "$SCRIPT" sync "$TARGET" >"$TMP/sync-ignored.out" 2>&1; check $? "sync refuses to delete a git-ignored file in a mirrored folder"
grep -q '^  sys42/method/templates/en/notes.local.md$' "$TMP/sync-ignored.out" && ! grep -q 'sys42/.obsidian/notes.local.md' "$TMP/sync-ignored.out" \
  && [ -f "$TARGET/sys42/method/templates/en/notes.local.md" ]
check $? "the refusal names it (not the ignored file sync would keep), and it stays"
rm "$TARGET/sys42/method/templates/en/notes.local.md" "$TARGET/sys42/.obsidian/notes.local.md"
# a local virtualenv (excluded and ignored) neither blocks sync nor is touched by it
mkdir -p "$TARGET/sys42/method/scripts/.venv/bin" && echo "venv" > "$TARGET/sys42/method/scripts/.venv/bin/python"
"$SCRIPT" sync "$TARGET" >"$TMP/sync-venv.out" 2>&1; check $? "a local .venv does not block sync"
[ "$(cat "$TARGET/sys42/method/scripts/.venv/bin/python")" = "venv" ]; check $? "and sync leaves it alone"
rm -rf "$TARGET/sys42/method/scripts/.venv"
# uncommitted files sync never touches: the project's own docs and wiki pages
mkdir -p "$TARGET/docs" && echo "notes" > "$TARGET/docs/project-notes.md"
echo "draft" > "$TARGET/sys42/spec/wiki/goals/GOAL-002-draft.md"
"$SCRIPT" sync "$TARGET" >"$TMP/sync-own.out" 2>&1; check $? "uncommitted files sync would keep do not block it"
[ "$(cat "$TARGET/docs/project-notes.md")" = "notes" ] && [ "$(cat "$TARGET/sys42/spec/wiki/goals/GOAL-002-draft.md")" = "draft" ]
check $? "and sync keeps them"

echo "== launcher without a reachable release (meta#132)"
cp "$TARGET/sys42/dashboard.sh" "$TMP/launcher.before"
DASH_LAUNCHER_URL="file://$TMP/nowhere/v%s/dashboard.sh" "$SCRIPT" sync "$TARGET" >"$TMP/sync-offline.out" 2>&1
check $? "sync still runs when the launcher cannot be downloaded"
cmp -s "$TMP/launcher.before" "$TARGET/sys42/dashboard.sh" && grep -q 'dashboard.sh unchanged' "$TMP/sync-offline.out"
check $? "and keeps the project's launcher, saying so"
DASH_LAUNCHER_URL="file://$TMP/nowhere/v%s/dashboard.sh" "$SCRIPT" new "$TMP/offline-new" --name "Offline" --no-git >"$TMP/new-offline.out" 2>&1
check $? "new still runs when the launcher cannot be downloaded"
cmp -s "$SRC_ROOT/sys42/dashboard.sh" "$TMP/offline-new/sys42/dashboard.sh" && grep -q 'WARNING: could not download the launcher' "$TMP/new-offline.out"
check $? "and copies this repository's launcher, with a warning"

echo "== sync compares the pinned dashboard release with the source's (systems42#207)"
PINS="$TMP/pins"
"$SCRIPT" new "$PINS" --name "Pins" >/dev/null 2>&1
pinsq() { git -C "$PINS" -c user.name=test -c user.email=test@example.invalid "$@"; }
set_pin() {  # set_pin <version>: the project names this dashboard release, committed
  sed -i.bak "s|^dashboard_version:.*|dashboard_version: $1|" "$PINS/sys42/sys42.yaml" && rm "$PINS/sys42/sys42.yaml.bak"
  pinsq add -A && pinsq commit -q --allow-empty -m "pin $1"
}
sync_pins() { "$SCRIPT" sync "$PINS" >"$TMP/pins.out" 2>&1; }
USED="This method is used with dashboard $PIN."
sync_pins && ! grep -qF "$USED" "$TMP/pins.out"
check $? "the same release gets no hint"
mkdir -p "$TMP/launchers/v0.1.0"
printf '#!/usr/bin/env bash\n# launcher of dashboard 0.1.0\n' > "$TMP/launchers/v0.1.0/dashboard.sh"
set_pin '"0.1.0"'
sync_pins && grep -qF "$USED The project names 0.1.0." "$TMP/pins.out" && grep -qF "Set dashboard_version: \"$PIN\"" "$TMP/pins.out"
check $? "an older release gets a hint with the one to set, and sync still succeeds"
set_pin "\"$PIN\""
sync_pins && cmp -s "$TMP/launchers/v$PIN/dashboard.sh" "$PINS/sys42/dashboard.sh" && ! grep -qF "$USED" "$TMP/pins.out"
check $? "following the hint (set, commit, sync) installs that launcher and ends the hint"
set_pin '"99.0.0"'
sync_pins && grep -qF "$USED The project names 99.0.0." "$TMP/pins.out" && ! grep -qF "Set dashboard_version" "$TMP/pins.out"
check $? "a newer release is named, without advice to go back"
set_pin ''
sync_pins && grep -qF "$USED The project names none." "$TMP/pins.out" && grep -qF "Set dashboard_version: \"$PIN\"" "$TMP/pins.out"
check $? "a project that names no release gets the hint"
set_pin 'local'
sync_pins && ! grep -qF "$USED" "$TMP/pins.out"
check $? "dashboard_version: local gets no hint"

echo "== harvest"
cp "$TMP/manifest.before" "$MANIFEST"
tmpl="$(ls "$TARGET/sys42/method/templates/en"/*.md | head -1)"
echo "# harvested tweak" >> "$tmpl"
mkdir -p "$TARGET/sys42/spec/wiki/risk-registers" && touch "$TARGET/sys42/spec/wiki/risk-registers/.gitkeep"
printf -- '---\nid: DR-002\ntitle: "Risk registers as a content type"\n---\n' > "$TARGET/sys42/spec/wiki/decisions/DR-002-risk-registers.md"
echo "identity: changed" >> "$TARGET/sys42/sys42.yaml"
echo "content" > "$TARGET/sys42/spec/wiki/goals/GOAL-002-bar.md"
# skills (DR-037): an edit to a shipped skill, and a new skill with its Claude link
echo "# harvested skill tweak" >> "$TARGET/.agents/skills/sys42-capture/SKILL.md"
mkdir -p "$TARGET/.agents/skills/new-skill"
printf -- '---\nname: new-skill\ndescription: A skill the project wrote.\n---\n' > "$TARGET/.agents/skills/new-skill/SKILL.md"
ln -s ../../.agents/skills/new-skill "$TARGET/.claude/skills/new-skill"
# junk the excludes must keep out
echo junk > "$TARGET/.agents/skills/.DS_Store"
mkdir -p "$TARGET/docs" && echo "dev notes" > "$TARGET/docs/notes.md"
"$SCRIPT" harvest "$TARGET" --out "$TMP/h.patch" >"$TMP/harvest.out" 2>&1 || { cat "$TMP/harvest.out"; echo "harvest failed"; exit 1; }
grep -q '^+# harvested tweak' "$TMP/h.patch"; check $? "patch carries the template edit"
grep -q "^+++ b/sys42/method/templates/en/$(basename "$tmpl")" "$TMP/h.patch"; check $? "patch paths carry a/ b/ prefixes"
grep -q '^+++ b/.claude/skills/own-skill/SKILL.md' "$TMP/h.patch"; check $? "patch carries a skill the project added"
grep -q '^+++ b/.agents/skills/own-agent-skill/SKILL.md' "$TMP/h.patch"; check $? "patch carries an .agents skill the project added"
grep -q '^--- /dev/null' "$TMP/h.patch"; check $? "added files use /dev/null so git apply creates them"
! grep -q 'wiki.yaml\|GOAL-002\|identity: changed' "$TMP/h.patch"; check $? "patch excludes identity files and wiki content"
! grep -q '^+++ b/README.md\|^+++ b/CHANGELOG.md' "$TMP/h.patch"; check $? "patch leaves the project's README and changelog out (meta#141)"
! grep -q 'install-manifest.json' "$TMP/h.patch"; check $? "patch leaves the project's install manifest out"
! grep -q '1970-01-01' "$TMP/h.patch"; check $? "no epoch timestamps left in the patch"
[ "$(grep -c '^+# harvested skill tweak' "$TMP/h.patch")" -eq 1 ]; check $? "a skill edit appears once in the patch"
grep -q '^+++ b/.agents/skills/sys42-capture/SKILL.md' "$TMP/h.patch"; check $? "the skill edit comes through its canonical .agents path"
! grep -q '\.claude/skills/sys42-capture' "$TMP/h.patch"; check $? "nothing comes through the skill's .claude link"
grep -q '^+++ b/.agents/skills/new-skill/SKILL.md' "$TMP/h.patch"; check $? "patch adds a new skill under .agents"
! grep -q '\.claude/skills/new-skill' "$TMP/h.patch"; check $? "patch leaves generated Claude adapters out"
! grep -qE 'DS_Store|docs/notes\.md' "$TMP/h.patch"; check $? "patch excludes system junk and project documentation"
git -C "$SRC_ROOT" apply --check "$TMP/h.patch"; check $? "patch applies here (git apply --check)"
APPLIED="$TMP/applied"
rsync -a --exclude .git --exclude .venv --exclude __pycache__ "$SRC_ROOT/" "$APPLIED/"
(cd "$APPLIED" && git apply "$TMP/h.patch"); check $? "patch applies to a copy of this repository"
[ -f "$APPLIED/.agents/skills/new-skill/SKILL.md" ] && [ ! -e "$APPLIED/.claude/skills/new-skill" ]
check $? "applied, the new canonical skill is ready for Claude copy generation"
grep -q '^# harvested skill tweak' "$APPLIED/.agents/skills/sys42-capture/SKILL.md" && [ ! -L "$APPLIED/.claude/skills/sys42-capture" ]
check $? "applied, the skill edit lands in .agents and the generated Claude copy is not harvested"
grep -q 'sys42/spec/wiki/risk-registers/' "$TMP/harvest.out"; check $? "reports the project's new wiki folder"
grep -q 'DR-002-risk-registers — Risk registers as a content type' "$TMP/harvest.out"; check $? "lists the project's decision records with their titles"
! grep -q 'DR-001-record-architecture-decisions' "$TMP/harvest.out"; check $? "does not list this repository's decision records"
grep -q 'as DR-[0-9][0-9][0-9] onward' "$TMP/harvest.out"; check $? "names the next free DR number here"
! grep -q 'decisions/DR-' "$TMP/h.patch"; check $? "patch carries no decision record"
! grep -q 'theme-story' "$TMP/h.patch"; check $? "patch carries no project stereotype"
"$SCRIPT" harvest "$TARGET" >"$TMP/harvest2.out" 2>&1; check $? "harvest without --out succeeds"
rm -f "$MANIFEST"
ls "$SRC_ROOT"/harvest-foo-shop-[0-9]*.patch >/dev/null 2>&1; check $? "default patch lands in the source root, named after the project (no yaml comment in the name)"
rm -f "$SRC_ROOT"/harvest-foo-shop-*.patch
grep -q '^harvest-\*\.patch$' "$SRC_ROOT/.gitignore"; check $? ".gitignore keeps harvest patches out of git"

echo "== sync: a product folder held in a git submodule"
SUBP="$TMP/subproj"
"$SCRIPT" new "$SUBP" --name "Sub" >/dev/null 2>&1 || { echo "new (subproj) failed"; exit 1; }
gitq() { git -c user.name=test -c user.email=test@example.invalid -c protocol.file.allow=always "$@"; }
mkdir -p "$TMP/patterns-repo" && cp -R "$SRC_ROOT/sys42/method/docs/patterns/." "$TMP/patterns-repo/"
git -C "$TMP/patterns-repo" init -q && gitq -C "$TMP/patterns-repo" add -A && gitq -C "$TMP/patterns-repo" commit -q -m init
git -C "$SUBP" rm -rq sys42/method/docs/patterns && gitq -C "$SUBP" submodule add -q "$TMP/patterns-repo" sys42/method/docs/patterns \
  && gitq -C "$SUBP" commit -q -m "patterns as a submodule"
"$SCRIPT" sync "$SUBP" >"$TMP/sub-clean.out" 2>&1; check $? "sync runs over a clean submodule"
! grep -q 'fatal:' "$TMP/sub-clean.out"; check $? "and no git check fails on its paths"
# git reports a dirty submodule as one path (sys42/method/docs/patterns), not as the edited file
echo "edited" >> "$SUBP/sys42/method/docs/patterns/README.md"
! "$SCRIPT" sync "$SUBP" >"$TMP/sub-dirty.out" 2>&1; check $? "sync refuses to overwrite an edit inside a submodule"
grep -q '^  sys42/method/docs/patterns/README.md$' "$TMP/sub-dirty.out" && tail -1 "$SUBP/sys42/method/docs/patterns/README.md" | grep -q edited
check $? "the refusal names the edited file, which stays as it was"
git -C "$SUBP/sys42/method/docs/patterns" checkout -q -- README.md
# git settings that hide a submodule's edits from `git status` must not
# hide them from sync: an edited file and an untracked one, under each setting
echo "edited" >> "$SUBP/sys42/method/docs/patterns/README.md"
for setting in "submodule.sys42/method/docs/patterns.ignore=dirty" "submodule.sys42/method/docs/patterns.ignore=untracked" \
               "submodule.sys42/method/docs/patterns.ignore=all" "diff.ignoreSubmodules=all"; do
  git -C "$SUBP" config "${setting%%=*}" "${setting#*=}"
  ! "$SCRIPT" sync "$SUBP" >"$TMP/sub-hidden.out" 2>&1 && grep -q '^  sys42/method/docs/patterns/README.md$' "$TMP/sub-hidden.out" \
    && tail -1 "$SUBP/sys42/method/docs/patterns/README.md" | grep -q edited
  check $? "with $setting, sync still refuses to overwrite the edit"
  git -C "$SUBP" config --unset "${setting%%=*}"
done
git -C "$SUBP/sys42/method/docs/patterns" checkout -q -- README.md
# a file the submodule's own repository ignores: only that repository can say so
sm_file="$(cd "$SUBP/sys42/method/docs/patterns" && ls | grep -v '^README.md$' | head -1)"
gitq -C "$SUBP/sys42/method/docs/patterns" rm -q --cached -- "$sm_file" && gitq -C "$SUBP/sys42/method/docs/patterns" commit -q -m untrack \
  && gitq -C "$SUBP" commit -q -am "submodule moved"
printf '%s\n' "$sm_file" >> "$(git -C "$SUBP/sys42/method/docs/patterns" rev-parse --absolute-git-dir)/info/exclude"
echo "mine" >> "$SUBP/sys42/method/docs/patterns/$sm_file"
! "$SCRIPT" sync "$SUBP" >"$TMP/sub-ignored.out" 2>&1; check $? "sync refuses to overwrite a file the submodule ignores"
grep -q "^  sys42/method/docs/patterns/$sm_file\$" "$TMP/sub-ignored.out"; check $? "the refusal names it"
# when a safety check cannot be completed, sync stops instead of guessing
mkdir -p "$TMP/badgit" && cat > "$TMP/badgit/git" <<EOF
#!/bin/sh
case " \$* " in *" check-ignore "*) echo "fatal: simulated failure" >&2; exit 128 ;; esac
exec "$(command -v git)" "\$@"
EOF
chmod +x "$TMP/badgit/git"
! PATH="$TMP/badgit:$PATH" "$SCRIPT" sync "$SUBP" >"$TMP/sub-fail.out" 2>&1; check $? "sync stops when the git-ignore check fails"
grep -q 'could not check' "$TMP/sub-fail.out" && grep -q 'mine' "$SUBP/sys42/method/docs/patterns/$sm_file"
check $? "it says so and changes nothing"

echo "== harvest: --out into a missing directory"
! "$SCRIPT" harvest "$TARGET" --out "$TMP/no/such/dir/h.patch" >"$TMP/harvest-badout.out" 2>&1
check $? "harvest refuses an --out whose directory does not exist"
grep -q 'does not exist' "$TMP/harvest-badout.out"; check $? "the refusal names the missing directory"

echo "== new and sync refuse a source AGENTS.md without a valid Systems42 block"
BADSRC="$TMP/bad-source"
mkdir -p "$BADSRC/sys42/method" && cp -R "$SRC_ROOT/sys42/method/scripts" "$BADSRC/sys42/method/"
B=$'<!-- sys42:begin (managed by Systems42; do not edit inside) -->'
for agents in "# no block" "$B"$'\nfirst\n'"$B"$'\nsecond\n<!-- sys42:end -->' $'<!-- sys42:end -->\n'"$B" \
    $'<!-- sys42:begin -->\nshort marker\n<!-- sys42:end -->'; do
  printf '%s\n' "$agents" > "$BADSRC/AGENTS.md"
  ! "$BADSRC/sys42/method/scripts/new-project.sh" new "$TMP/bad-new" --name X --no-git >"$TMP/bad-new.out" 2>&1 \
    && [ ! -e "$TMP/bad-new" ] && grep -q 'no valid Systems42 block' "$TMP/bad-new.out"
  check $? "new refuses before it creates anything: $(head -c 24 "$BADSRC/AGENTS.md" | tr '\n' ' ')"
  before="$(cd "$TARGET" && git status --porcelain && git rev-parse HEAD)"
  ! "$BADSRC/sys42/method/scripts/new-project.sh" sync "$TARGET" >"$TMP/bad-sync.out" 2>&1 \
    && [ "$(cd "$TARGET" && git status --porcelain && git rev-parse HEAD)" = "$before" ] \
    && grep -q 'no valid Systems42 block' "$TMP/bad-sync.out"
  check $? "sync refuses before it changes anything: $(head -c 24 "$BADSRC/AGENTS.md" | tr '\n' ' ')"
done

echo "== harvest refuses a non-project directory"
mkdir -p "$TMP/not-a-project"
! "$SCRIPT" harvest "$TMP/not-a-project" >/dev/null 2>&1; check $? "harvest refuses a directory without sys42/sys42.yaml"

echo "== migrate-layout: an old root-layout project moves into sys42/ (DR-049)"
OLD="$TMP/old-layout"
mkdir -p "$OLD" && git -C "$SRC_ROOT" archive 38a597f | tar -x -C "$OLD"
rm -f "$OLD/meta.mk"
oldq() { git -C "$OLD" -c user.name=test -c user.email=test@example.invalid "$@"; }
git -C "$OLD" init -q && oldq add -A && oldq commit -q -m "old layout"
git -C "$OLD" remote add origin https://github.com/systems42-org/old-layout
! "$SCRIPT" sync "$OLD" >"$TMP/old-sync.out" 2>&1 && grep -q 'migrate-layout.py' "$TMP/old-sync.out"
check $? "sync refuses a project in the old root layout and names migrate-layout.py"
ML="$SRC_ROOT/sys42/method/scripts/migrate-layout.py"
echo "stray" > "$OLD/_system/apps.txt" && oldq add -A && oldq commit -q -m stray
! python3 "$ML" "$OLD" >"$TMP/ml-unknown.out" 2>&1 && grep -q 'apps.txt' "$TMP/ml-unknown.out" && [ -d "$OLD/_system" ]
check $? "migrate-layout stops at a file in _system/ it does not know, and moves nothing"
oldq rm -q _system/apps.txt && oldq commit -q -m "no stray"
sed -i.bak 's/^version: "0.7"/version: "0.6"/' "$OLD/_system/metamodel/metamodel-version.md" && rm "$OLD/_system/metamodel/metamodel-version.md.bak"
oldq commit -q -am "pretend 0.6"
! python3 "$ML" "$OLD" >"$TMP/ml-old.out" 2>&1 && grep -q 'needs 0.7' "$TMP/ml-old.out" && [ -d "$OLD/_system" ]
check $? "migrate-layout refuses a metamodel older than 0.7, and moves nothing"
oldq revert --no-edit HEAD >/dev/null
python3 "$ML" --method-source "$OLD" >"$TMP/ml-1.out" 2>&1 && oldq add -A && oldq commit -q -m moves \
  && [ -f "$OLD/sys42/sys42.yaml" ] && [ ! -e "$OLD/_system" ] && [ ! -e "$OLD/wiki" ] \
  && [ -d "$OLD/sys42/spec/raw/captured" ] && [ ! -e "$OLD/sys42/spec/raw/ingested" ] && [ -f "$OLD/sys42/method/AGENTS.md" ]
check $? "the first run moves everything into sys42/"
[ ! -e "$OLD/docs/superpowers" ] && [ -f "$OLD/maintainer/superpowers/plans/2026-09-06-tsu-demo-starter.md" ]
check $? "the method-source migration still moves legacy notes"
[ -z "$(git -C "$OLD" show -M --name-status HEAD | grep -E '^(A|M)\s' | grep -v '\.gitignore$')" ]
check $? "the first run only renames and deletes (and ignores Obsidian state), so Git keeps every file's history"
python3 "$ML" --method-source "$OLD" >"$TMP/ml-2.out" 2>&1 && oldq add -A && oldq commit -q -m rewrites \
  && ! grep -rq '^ingested-pages:' "$OLD/sys42/spec/raw/sources" && grep -rq '^captured-pages:' "$OLD/sys42/spec/raw/sources" \
  && ! grep -rq '^status: ingested' "$OLD/sys42/spec/raw/sources" && grep -q 'sys42:begin' "$OLD/AGENTS.md" \
  && ! grep -q '](../wiki/' "$OLD/sys42/spec/index.md"
check $? "the second run rewrites source fields, index links and the AGENTS.md block"
ok_sums=1
for f in "$OLD"/sys42/spec/raw/sources/SRC-*.md; do
  o="$(sed -n 's/^origin: *//p' "$f")"; h="$(sed -n 's/^sha256: *//p' "$f")"
  case "$o" in raw/captured/*) ;; *) continue ;; esac
  [ -f "$OLD/sys42/spec/$o" ] || continue   # a folder source has no single checksum
  [ -z "$h" ] || [ "$(shasum -a 256 "$OLD/sys42/spec/$o" | cut -d ' ' -f 1)" = "$h" ] || ok_sums=0
done
[ "$ok_sums" -eq 1 ]; check $? "every captured source still matches its checksum"
python3 "$ML" --method-source "$OLD" >"$TMP/ml-3.out" 2>&1 && grep -q 'nothing to do' "$TMP/ml-3.out" \
  && [ -z "$(git -C "$OLD" status --porcelain)" ]
check $? "a third run changes nothing"
mkdir -p "$OLD/.agents/skills/capture" "$OLD/.agents/skills/my-own" && echo x > "$OLD/.agents/skills/capture/SKILL.md" \
  && echo x > "$OLD/.agents/skills/my-own/SKILL.md" && ln -s ../../.agents/skills/capture "$OLD/.claude/skills/capture" \
  && oldq add -A && oldq commit -q -m "a retired skill and an own one"
! "$SCRIPT" sync "$OLD" --force >"$TMP/ml-sync-raw.out" 2>&1 && grep -qF 'install.py migrate --target' "$TMP/ml-sync-raw.out"
check $? "sync refuses a project that still has sys42/spec/raw/ and names install.py migrate"
# The route from 0.7: migrate-layout, sync from a method at metamodel 0.8, migrate, sync (DR-054).
M08="$TMP/method-0.8"
mkdir -p "$M08" && git -C "$SRC_ROOT" archive v0.1.0-rc.3 | tar -x -C "$M08"
"$M08/sys42/method/scripts/new-project.sh" sync "$OLD" --force >"$TMP/ml-sync.out" 2>&1 && oldq add -A && oldq commit -q -m "synced at 0.8" \
  && python3 "$OLD/sys42/method/scripts/metamodel-lint.py" >"$TMP/ml-lint.out" 2>&1
check $? "the moved project syncs from a 0.8 method and passes its metamodel lint"
# migrate commits as the project does: give it an identity, as a real project has.
git -C "$OLD" config user.name test && git -C "$OLD" config user.email test@example.invalid
python3 "$SRC_ROOT/sys42/method/scripts/install.py" migrate --target "$OLD" >"$TMP/ml-migrate.out" 2>&1 \
  && [ -d "$OLD/sys42/spec/inbox" ] && [ -d "$OLD/sys42/spec/archive/captured" ] && [ ! -e "$OLD/sys42/spec/raw" ] \
  && [ -z "$(git -C "$OLD" status --porcelain)" ] \
  && git -C "$OLD" log -4 --format=%s | grep -x 'Migrate: metamodel 0.8 to 9 (move)' >/dev/null
check $? "install.py migrate moves the project to inbox/ and archive/ in commits of its own"
ok_sums=1
for f in "$OLD"/sys42/spec/archive/sources/SRC-*.md; do
  o="$(sed -n 's/^origin: *//p' "$f")"; h="$(sed -n 's/^sha256: *//p' "$f")"
  case "$o" in archive/captured/*) ;; *) ok_sums=0; continue ;; esac
  [ -f "$OLD/sys42/spec/$o" ] || continue   # a folder source has no single checksum
  [ -z "$h" ] || [ "$(shasum -a 256 "$OLD/sys42/spec/$o" | cut -d ' ' -f 1)" = "$h" ] || ok_sums=0
done
[ "$ok_sums" -eq 1 ]; check $? "after migrate every origin names archive/captured/ and still matches its checksum"
python3 "$SRC_ROOT/sys42/method/scripts/install.py" migrate --target "$OLD" >"$TMP/ml-migrate-2.out" 2>&1 \
  && grep -qF 'nothing to migrate' "$TMP/ml-migrate-2.out"
check $? "a second migrate before sync changes nothing"
# The lint since 9 reports placeholder links such as [[FR-...]]; this old wiki
# names four in prose, which a code span keeps as text, as on main.
python3 - "$OLD/sys42/spec/wiki" <<'PY'
import re, sys
from pathlib import Path
for page in Path(sys.argv[1]).rglob("*.md"):
    text = page.read_text(encoding="utf-8")
    new = re.sub(r"(?<!`)(\[\[[A-Z]+-(?:\.\.\.|…)\]\])(?!`)", r"`\1`", text)
    if new != text:
        page.write_text(new, encoding="utf-8")
PY
# Metamodel 10 renamed the scope field of a use case. The version file still
# says 0.8 here, so sync must judge by the pages.
UC="$OLD/sys42/spec/wiki/functional-requirements/FR-900-order.md"
mkdir -p "$(dirname "$UC")" && printf '%s\n' '---' 'id: FR-900' 'type: functional-requirement' 'title: Order' \
  'stereotype: use-case' 'level: sea' 'scope-building-block: "[[CTX-001-x]]"' '---' '' '# Order' > "$UC"
oldq add -A && oldq commit -q -m "a use case at metamodel 9"
! "$SCRIPT" sync "$OLD" --force >"$TMP/ml-sync-scope.out" 2>&1 && grep -qF 'install.py migrate --target' "$TMP/ml-sync-scope.out" \
  && grep -qF 'FR-900-order.md' "$TMP/ml-sync-scope.out" && [ -z "$(git -C "$OLD" status --porcelain)" ]
check $? "sync refuses a use case that still has scope-building-block: and names install.py migrate"
python3 "$SRC_ROOT/sys42/method/scripts/install.py" migrate --target "$OLD" >"$TMP/ml-migrate-3.out" 2>&1 \
  && grep -qx 'use-case-scope: "\[\[CTX-001-x\]\]"' "$UC"
check $? "install.py migrate renames the field"
rm "$UC" && oldq add -A && oldq commit -q -m "remove the use case again"
"$SCRIPT" sync "$OLD" --force >"$TMP/ml-sync-10.out" 2>&1 && oldq add -A && oldq commit -q -m "synced at 10" \
  && grep -q '^version: "10"' "$OLD/sys42/method/metamodel/metamodel-version.md" \
  && { python3 "$OLD/sys42/method/scripts/metamodel-lint.py" >"$TMP/ml-lint-10.out" 2>&1 || true; } \
  && grep -q '^metamodel-lint: ' "$TMP/ml-lint-10.out" \
  && ! grep '^  - ' "$TMP/ml-lint-10.out" | grep -qvE 'resolves to no file|cites inbox file'
# This old wiki has dead links and inbox citations of its own (systems42#214).
check $? "after migrate the project syncs to 10 and passes the metamodel lint, apart from its old citations"
[ ! -e "$OLD/.agents/skills/capture" ] && [ ! -L "$OLD/.claude/skills/capture" ] && [ -f "$OLD/.agents/skills/my-own/SKILL.md" ] \
  && grep -qF 'removed .agents/skills/capture' "$TMP/ml-sync.out"
check $? "sync removes a skill the product no longer ships and keeps the project's own"

echo "== migrate-layout: a project's own brand folder, pinned links, Obsidian state"
PRJ="$TMP/old-project"
mkdir -p "$PRJ" && git -C "$SRC_ROOT" archive 38a597f | tar -x -C "$PRJ"
rm -f "$PRJ/meta.mk"
prjq() { git -C "$PRJ" -c user.name=test -c user.email=test@example.invalid "$@"; }
git -C "$PRJ" init -q && git -C "$PRJ" remote add origin https://github.com/acme/foo-shop
mv "$PRJ/brand" "$PRJ/branding"
sed -i.bak 's|^brand:.*|brand: branding/  # own marks|' "$PRJ/_system/wiki.yaml" && rm "$PRJ/_system/wiki.yaml.bak"
printf '%s\n' '[pinned](https://github.com/acme/foo-shop/blob/1ace642/_system/README.md)' \
  '[live](https://github.com/acme/foo-shop/blob/main/_system/README.md)' > "$PRJ/docs/links.md"
mkdir -p "$PRJ/custom/brand" && echo "unrelated" > "$PRJ/custom/brand/notes.md"
prjq add -A && prjq commit -q -m "old layout"
echo '{"active": "x"}' > "$PRJ/.obsidian/workspace.json"
python3 "$ML" "$PRJ" >"$TMP/prj-1.out" 2>&1 && prjq add -A \
  && [ -z "$(git -C "$PRJ" diff --cached --name-only | grep workspace)" ] \
  && grep -qx 'sys42/.obsidian/workspace.json' "$PRJ/.gitignore" && [ -f "$PRJ/sys42/.obsidian/workspace.json" ]
check $? "the move keeps Obsidian's window state out of git at its new place"
[ -f "$PRJ/docs/superpowers/plans/2026-09-06-tsu-demo-starter.md" ] && [ ! -e "$PRJ/maintainer/superpowers" ]
check $? "a project migration keeps its legacy notes at their original path"
prjq commit -q -m moves && python3 "$ML" "$PRJ" >"$TMP/prj-2.out" 2>&1 && prjq add -A && prjq commit -q -m rewrites
[ -d "$PRJ/branding" ] && grep -q '^brand: branding/  # own marks' "$PRJ/sys42/sys42.yaml" \
  && grep -qF 'git mv branding sys42/custom/branding' "$TMP/prj-2.out" && grep -qF 'set brand: custom/branding/' "$TMP/prj-2.out"
check $? "a brand folder outside sys42/ stays put, and the script says how to move it"
python3 "$ML" "$PRJ" >"$TMP/prj-3.out" 2>&1 && grep -qF 'git mv branding' "$TMP/prj-3.out"
check $? "a later run repeats what is left to do by hand"
grep -qF 'names dashboard release 0.25.0' "$TMP/prj-2.out" && grep -qF 'dashboard_version: "0.26.0"' "$TMP/prj-2.out"
check $? "a dashboard release from before the sys42/ layout is named, with the one to set"
git -C "$PRJ" mv branding sys42/custom/branding && sed -i.bak -e 's|^brand: branding/|brand: custom/branding/|' \
  -e 's|^dashboard_version: "0.25.0"|dashboard_version: "0.26.0"|' "$PRJ/sys42/sys42.yaml" \
  && rm "$PRJ/sys42/sys42.yaml.bak" && prjq commit -q -am "brand moved" && python3 "$ML" "$PRJ" >"$TMP/prj-4.out" 2>&1 \
  && ! grep -qF 'git mv branding' "$TMP/prj-4.out" && ! grep -qF 'names dashboard release' "$TMP/prj-4.out"
check $? "once moved as told, the brand and the release are no longer listed"
grep -qF 'still name paths of the old layout' "$TMP/prj-2.out" && grep -qF 'sys42/spec/wiki/' "$TMP/prj-2.out" \
  && ! grep -qE 'still name paths.*(sys42/method/|sys42/spec/raw/|CHANGELOG\.md|docs/links\.md)' "$TMP/prj-2.out"
check $? "files that still name old paths are listed, without the method, raw sources, changelogs and pinned links"
grep -qF 'blob/1ace642/_system/README.md' "$PRJ/sys42/method/docs/links.md" 2>/dev/null \
  || grep -qF 'blob/1ace642/_system/README.md' "$PRJ/docs/links.md"
check $? "a link pinned to a commit keeps its path"
grep -rqF 'blob/main/sys42/method/README.md' "$PRJ/docs/links.md" "$PRJ/sys42/method/docs/" 2>/dev/null
check $? "a link to a branch follows the move"

echo "== sync stops when wiki.yaml names no language (meta#65)"
"$SCRIPT" new "$TMP/nolang" --name "No Lang" --no-git >/dev/null 2>&1
sed -i.bak '/^language:/d' "$TMP/nolang/sys42/sys42.yaml" && rm -f "$TMP/nolang/sys42/sys42.yaml.bak"
echo "edited" >> "$TMP/nolang/sys42/method/anchors/req42.md"
! "$SCRIPT" sync "$TMP/nolang" >"$TMP/nolang.out" 2>&1 && grep -q 'names no project language' "$TMP/nolang.out" \
  && grep -q 'sys42/custom/conventions.md' "$TMP/nolang.out" && tail -1 "$TMP/nolang/sys42/method/anchors/req42.md" | grep -q edited
check $? "sync stops, names the setting and sys42/custom/conventions.md, and changes nothing"
for value in "language: null" "language: zz" "language:"; do
  echo "$value" >> "$TMP/nolang/sys42/sys42.yaml"
  ! "$SCRIPT" sync "$TMP/nolang" >"$TMP/nolang.out" 2>&1 && grep -q 'Set the language' "$TMP/nolang.out" \
    && tail -1 "$TMP/nolang/sys42/method/anchors/req42.md" | grep -q edited
  check $? "sync stops at '$value' and changes nothing"
  sed -i.bak '/^language:/d' "$TMP/nolang/sys42/sys42.yaml" && rm -f "$TMP/nolang/sys42/sys42.yaml.bak"
done

echo "== sync refuses a non-project directory"
mkdir -p "$TMP/not-a-project"
! "$SCRIPT" sync "$TMP/not-a-project" >/dev/null 2>&1; check $? "refuses a directory without sys42/sys42.yaml"

echo
if [ "$failures" -eq 0 ]; then echo "all checks passed"; else echo "$failures check(s) failed"; exit 1; fi
