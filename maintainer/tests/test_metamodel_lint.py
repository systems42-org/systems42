"""The metamodel (DR-035) and its consumers — templates, wiki folders,
anchors — must agree. `sys42/method/scripts/metamodel-lint.py`
diffs them; this test just runs it so the drift shows up with the other
contract tests. No pytest dependency.

Run from the repository root:
    python3 maintainer/tests/test_metamodel_lint.py
"""
import re
import hashlib
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
LINT = Path("sys42") / "method" / "scripts" / "metamodel-lint.py"


def test_metamodel_lint_passes():
    r = subprocess.run([sys.executable, str(REPO / LINT)],
                       capture_output=True, text=True, cwd=REPO)
    assert r.returncode == 0, r.stdout + r.stderr
    print(r.stdout.strip())


def test_broken_input_is_a_finding_not_a_crash():
    # a copy of the files the lint reads, then broken on purpose: a template
    # without frontmatter, no wiki/, no Agile notation, a section declared twice
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        for rel in ("sys42/method/metamodel", "sys42/method/anchors", "sys42/method/templates"):
            shutil.copytree(REPO / rel, root / rel)
        for rel in (LINT, LINT.with_name("fr_hierarchy.py"), LINT.with_name("metamodel.py"), LINT.with_name("roadmap.py"), LINT.with_name("layout.py")):
            (root / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(REPO / rel, root / rel)
        (root / "sys42" / "method" / "templates" / "en" / "template.goal.md").write_text("# no frontmatter\n", encoding="utf-8")
        (root / "sys42" / "method" / "metamodel" / "stereotypes" / "stereotype.functional-requirement.agile.md").unlink()
        fw = root / "sys42" / "method" / "metamodel" / "frameworks" / "framework.commons.md"
        fw.write_text(fw.read_text(encoding="utf-8").replace(
            "sections:\n", "sections:\n  - {id: R3, title: Functional Requirements, types: []}\n", 1),
            encoding="utf-8")
        r = subprocess.run([sys.executable, str(root / LINT)], capture_output=True, text=True, cwd=root)
    assert r.returncode == 1, r.stdout + r.stderr
    assert "Traceback" not in r.stderr, r.stderr
    assert "sys42/method/templates/en/template.goal.md: no frontmatter" in r.stdout, r.stdout
    assert "section R3 is declared by both" in r.stdout, r.stdout


def _fill_universal(root: Path) -> None:
    """Give the pages of a test the title, status and dates it leaves out."""
    spec = root / "sys42" / "spec"
    for path in [*(spec / "wiki").rglob("*.md"), *(spec / "archive" / "sources").glob("SRC-*.md")]:
        text = path.read_text(encoding="utf-8")
        if not text.startswith("---\n"):
            continue
        status = {"ISS": "open", "SRC": "captured"}.get(path.name[:3], "draft")
        lines = [f"{key}: {value}\n" for key, value in (
            ("title", "x"), ("status", status), ("created", "2026-01-01"), ("updated", "2026-01-01"))
            if not re.search(rf"^{key}:", text, re.M)]
        path.write_text("---\n" + "".join(lines) + text[4:], encoding="utf-8")


def _lint_copy(setup, *args: str, dangling: bool = False, fill: bool = True) -> subprocess.CompletedProcess:
    """Run the lint, with `args`, on a copy of the schema plus whatever `setup(root)` adds.
    Most tests link pages they do not create; those findings stay in the output only with `dangling`.
    Most leave out the title, status and dates of a page; without `fill` they stay out."""
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        for rel in ("sys42/method/metamodel", "sys42/method/anchors", "sys42/method/templates"):
            shutil.copytree(REPO / rel, root / rel)
        for rel in (LINT, LINT.with_name("fr_hierarchy.py"), LINT.with_name("metamodel.py"), LINT.with_name("roadmap.py"), LINT.with_name("layout.py")):
            (root / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(REPO / rel, root / rel)
        (root / "sys42" / "spec" / "wiki" / "functional-requirements").mkdir(parents=True)
        (root / "sys42" / "custom" / "stereotypes").mkdir(parents=True)
        (root / "sys42" / "custom" / "templates" / "en").mkdir(parents=True)
        setup(root)
        if fill:
            _fill_universal(root)
        r = subprocess.run([sys.executable, str(root / LINT), *args], capture_output=True, text=True, cwd=root)
    if not dangling:
        r.stdout = "".join(line for line in r.stdout.splitlines(keepends=True) if "resolves to no file" not in line)
    return r


def _fr(root: Path, name: str, extra: str) -> None:
    (root / "sys42" / "spec" / "wiki" / "functional-requirements" / f"{name}.md").write_text(
        f"---\nid: {name[:6]}\ntype: functional-requirement\ntitle: x\n{extra}---\n", encoding="utf-8")


def _page(root: Path, folder: str, name: str, type_name: str, extra: str = "") -> None:
    """A page of the given type; `name` is `PREFIX-NNN-slug`."""
    (root / folder).mkdir(parents=True, exist_ok=True)
    (root / folder / f"{name}.md").write_text(
        f"---\nid: {'-'.join(name.split('-')[:2])}\ntype: {type_name}\ntitle: x\n{extra}---\n", encoding="utf-8")


def test_fr_pages_need_stereotype_level_and_filled_required_fields():
    def setup(root):
        _fr(root, "FR-001-no-stereotype", "level: story\n")
        _fr(root, "FR-006-old-notation", "notation: agile\nlevel: story\n")
        _fr(root, "FR-002-empty-actor",
            "stereotype: use-case\nlevel: sea\nprimary-actor:\nuse-case-scope: \"[[BB-001-x]]\"\n")
        _fr(root, "FR-003-actor-on-agile", "stereotype: agile\nlevel: story\nprimary-actor: \"[[STK-001-x]]\"\n")
        _fr(root, "FR-004-ok", "stereotype: use-case\nlevel: sea\nprimary-actor: \"[[STK-001-x]]\"\n"
                               "use-case-scope: \"[[BB-001-x]]\"\nimplemented-by: [\"[[BB-002-y]]\"]\n")
        _fr(root, "FR-007-old-field", "stereotype: agile\nlevel: story\nbuilding-blocks: [\"[[BB-002-y]]\"]\n")
        # `aliases` is an optional universal field: allowed on any page.
        _fr(root, "FR-005-aliases-ok", "stereotype: agile\nlevel: story\naliases: [Old title]\n")
    r = _lint_copy(setup)
    assert "Traceback" not in r.stderr, r.stderr
    out = r.stdout
    assert "FR-001-no-stereotype.md: stereotype (missing) is not a functional-requirement stereotype" in out, out
    assert "FR-006-old-notation.md: notation is now stereotype (DR-044)" in out, out
    assert "FR-002-empty-actor.md: required field primary-actor is missing or empty" in out, out
    assert "FR-003-actor-on-agile.md: field primary-actor is not declared" in out, out
    assert "FR-007-old-field.md: field building-blocks is not declared" in out, out
    assert "FR-004-ok" not in out, out
    assert "FR-005-aliases-ok" not in out, out


def test_custom_stereotype_with_level_scoped_anchors():
    page = """---
type: metamodel
construct: stereotype
name: theme-story
title: Theme and story
extends: functional-requirement
levels: [theme, story]
fields: []
anchors:
  - user-story-format
  - {name: INVEST, levels: [story]}
  - {name: acceptance-criteria, levels: [epic]}
---

# Stereotype: theme and story
"""
    template = """# {{title}}

<!-- levels: theme, story -->
## Story

<!-- levels: feature -->
**Scope.**
"""

    def setup(root):
        (root / "sys42" / "custom" / "stereotypes" / "stereotype.functional-requirement.theme-story.md").write_text(
            page, encoding="utf-8")
        (root / "sys42" / "custom" / "templates" / "en" / "template.functional-requirement.theme-story.md").write_text(
            template, encoding="utf-8")
        _fr(root, "FR-001-story-under-theme", "stereotype: theme-story\nlevel: story\n")
    r = _lint_copy(setup)
    assert "Traceback" not in r.stderr, r.stderr
    assert "anchor acceptance-criteria names unknown level epic" in r.stdout, r.stdout
    assert "levels marker names unknown level feature" in r.stdout, r.stdout
    assert "FR-001-story-under-theme" not in r.stdout, r.stdout


def test_a_project_stereotype_needs_its_template():
    def setup(root):
        (root / "sys42" / "custom" / "stereotypes" / "stereotype.functional-requirement.shall.md").write_text(
            "---\ntype: metamodel\nconstruct: stereotype\nname: shall\nextends: functional-requirement\n"
            "levels: [requirement]\nfields: []\n---\n", encoding="utf-8")
        (root / "sys42" / "custom" / "stereotypes" / "stereotype.goal.dream.md").write_text(
            "---\ntype: metamodel\nconstruct: stereotype\nname: dream\nextends: goal\nfields: []\n---\n",
            encoding="utf-8")
    r = _lint_copy(setup)
    assert "template sys42/custom/templates/en/template.functional-requirement.shall.md missing" in r.stdout, r.stdout
    assert "stereotype.goal.dream.md: goal is not open to project stereotypes" in r.stdout, r.stdout


def test_templates_hold_only_the_page():
    """DR-044 points 22 to 27: keys match the fields, `super` only in a
    stereotype template and before the levels markers, no other comment, no
    placeholder in the frontmatter or nested in another."""
    def setup(root):
        en = root / "sys42" / "method" / "templates" / "en"
        p = en / "template.goal.vision.md"
        p.write_text(p.read_text(encoding="utf-8").replace("---\n---\n", "---\nslogan:\n---\n", 1)
                     .replace("**Objectives.**", "<!-- fill this in -->\n{a {nested} placeholder}\n**Objectives.**"),
                     encoding="utf-8")
        p = en / "template.constraint.md"
        p.write_text(p.read_text(encoding="utf-8").replace("category: technical", "category: {one of five}")
                     + "\n<!-- super -->\n", encoding="utf-8")
        p = en / "template.functional-requirement.use-case.md"
        p.write_text(p.read_text(encoding="utf-8") + "\n<!-- super -->\n", encoding="utf-8")
        (en / "template.functional-requirement.prose.md").unlink()
    r = _lint_copy(setup)
    out = r.stdout
    assert "stereotype.goal.vision.md: fields differ from sys42/method/templates/en/template.goal.vision.md" in out, out
    assert "template.goal.vision.md: comment other than an assembly marker" in out, out
    assert "template.goal.vision.md: nested placeholder" in out, out
    assert "template.constraint.md: placeholder in frontmatter" in out, out
    assert "template.constraint.md: <!-- super --> belongs only in a stereotype template" in out, out
    assert "template.functional-requirement.use-case.md: <!-- super --> must stand before the first levels marker" in out, out
    assert "template sys42/method/templates/en/template.functional-requirement.prose.md missing" in out, out


def test_stereotype_declarations_agree():
    def setup(root):
        t = root / "sys42" / "method" / "metamodel" / "types" / "type.domain-term.md"
        t.write_text(t.read_text(encoding="utf-8").replace("stereotypes: [entity, value-object, sum-type], doc: \"a sum",
                                                            "stereotypes: [entity, record], doc: \"a sum"), encoding="utf-8")
        s = root / "sys42" / "method" / "metamodel" / "stereotypes" / "stereotype.goal.vision.md"
        s.rename(s.with_name("stereotype.goal.visionary.md"))
        (root / "sys42" / "sys42.yaml").write_text(
            "default_stereotypes:\n  goal: dream\ndefault_notation: agile\n", encoding="utf-8")
    r = _lint_copy(setup)
    out = r.stdout
    assert "type.domain-term.md: field parent names unknown stereotype record" in out, out
    assert "stereotype.goal.visionary.md: file name must be stereotype.goal.vision.md" in out, out
    assert "default_stereotypes.goal dream is not one of its stereotypes" in out, out
    assert "default_notation is replaced by default_stereotypes" in out, out


def test_links_to_old_metamodel_names_are_flagged():
    def setup(root):
        (root / "sys42" / "spec" / "wiki" / "goals").mkdir(parents=True)
        (root / "sys42" / "spec" / "wiki" / "goals" / "GOAL-001-v.md").write_text(
            "---\nid: GOAL-001\ntype: goal\ntitle: v\nstereotype: vision\n---\n\n"
            "Written as [[notation-use-case|Cockburn use cases]], see `[[rel-goal]]` in code.\n", encoding="utf-8")
        (root / "sys42" / "spec" / "wiki" / "goals" / "GOAL-002-o.md").write_text(
            "---\nid: GOAL-002\ntype: goal\ntitle: o\nstereotype: objective\n---\n\n"
            "See [the rule](https://github.com/x/y/blob/main/_system/metamodel/rules/rule-fr-traces-to-goal.md).\n",
            encoding="utf-8")
    r = _lint_copy(setup)
    out = r.stdout
    assert "GOAL-001-v.md: links notation-use-case, now stereotype.functional-requirement.use-case" in out, out
    assert "rel-goal" not in out, out
    assert "GOAL-002-o.md: links rule-fr-traces-to-goal, now rule.fr-traces-to-goal" in out, out


def test_notations_left_in_an_old_folder_are_flagged():
    def setup(root):
        (root / "sys42" / "method" / "notations").mkdir()
        (root / "sys42" / "method" / "notations" / "README.md").write_text("old readme\n", encoding="utf-8")
        (root / "sys42" / "method" / "notations" / "shall.md").write_text("---\n---\n", encoding="utf-8")
    r = _lint_copy(setup)
    assert r.returncode != 0, r.stdout
    assert ("sys42/method/notations/shall.md: notations are stereotypes since metamodel 0.5 (DR-044); "
            "recreate it as a stereotype, see sys42/custom/stereotypes/README.md") in r.stdout, r.stdout
    assert "notations/README.md" not in r.stdout, r.stdout


def test_domain_terms_enforce_the_structure_contract():
    def setup(root):
        folder = root / "sys42/spec/wiki/domain-terms"
        folder.mkdir()
        for name, fields in {
            "DT-003-self": 'stereotype: entity\nrelationships: [{to: "[[DT-003-self]]", kind: generalization}]\n',
            "DT-001-plain": "attributes: [{name: key}]\n",
            "DT-002-model": 'stereotype: value-object\nparent: ["[[DT-001-plain]]"]\n'
                            'attributes: [{name: key, identifier: true}]\n'
                            'relationships: [{to: "[[DT-001-plain]]", kind: generalization, multiplicity: "1"}]\n',
        }.items():
            (folder / f"{name}.md").write_text(
                f"---\nid: {name[:6]}\ntype: domain-term\ntitle: {name}\n{fields}---\n", encoding="utf-8")

    r = _lint_copy(setup)
    assert "Traceback" not in r.stderr, r.stderr
    for message in ("DT-001-plain.md: field attributes is not declared by domain-term without a stereotype",
                    "only entities can have identifier attributes",
                    "relationship target must resolve to a structured domain term",
                    "parent must resolve to another domain term with stereotype sum-type",
                    "a term cannot generalize itself",
                    "generalization does not carry multiplicity"):
        assert message in r.stdout, r.stdout


def test_delivery_states_per_stereotype_and_strict_timestamps():
    ok = "delivery-checked: 2026-10-28T10:00:00+01:00\n"
    def setup(root):
        _fr(root, "FR-001-partial-story", "stereotype: agile\nlevel: story\ndelivery: partial\n" + ok)
        _fr(root, "FR-002-partial-use-case", "stereotype: use-case\nlevel: sea\nprimary-actor: \"[[STK-001-x]]\"\n"
                                            "use-case-scope: \"[[BB-001-x]]\"\ndelivery: partial\n" + ok)
        _fr(root, "FR-003-date-only", "stereotype: agile\nlevel: story\ndelivery: implemented\n"
                                     "delivery-checked: 2026-10-28\n")
        _fr(root, "FR-004-no-zone", "stereotype: agile\nlevel: story\ndelivery: implemented\n"
                                   "delivery-checked: 2026-10-28T12:00:00\n")
        _fr(root, "FR-005-epic", "stereotype: agile\nlevel: epic\ndelivery: implemented\n" + ok)
    r = _lint_copy(setup)
    assert "Traceback" not in r.stderr, r.stderr
    out = r.stdout
    assert "FR-001-partial-story.md: delivery partial is not allowed in stereotype agile" in out, out
    assert "FR-002-partial-use-case" not in out, out
    assert "FR-003-date-only.md: delivery-checked must be an ISO 8601 timestamp with time and timezone" in out, out
    assert "FR-004-no-zone.md: delivery-checked must be an ISO 8601 timestamp with time and timezone" in out, out
    assert "FR-005-epic.md: delivery is not allowed at agile level epic" in out, out


def test_use_case_implemented_only_with_its_refining_stories():
    ok = "delivery-checked: 2026-10-28T10:00:00+01:00\n"
    uc = ("stereotype: use-case\nlevel: sea\nprimary-actor: \"[[STK-001-x]]\"\n"
          "use-case-scope: \"[[BB-001-x]]\"\n")
    def setup(root):
        _fr(root, "FR-101-done", uc + "delivery: implemented\n" + ok)
        _fr(root, "FR-001-story-done", "stereotype: agile\nlevel: story\nparent: [\"[[FR-101-done]]\"]\n"
                                      "delivery: implemented\n" + ok)
        _fr(root, "FR-102-claims-done", uc + "delivery: implemented\n" + ok)
        _fr(root, "FR-002-story-unchecked", "stereotype: agile\nlevel: story\nparent: [\"[[FR-102-claims-done]]\"]\n")
        _fr(root, "FR-003-feature-empty", "stereotype: agile\nlevel: feature\nparent: [\"[[FR-102-claims-done]]\"]\n")
        _fr(root, "FR-103-partial", uc + "delivery: partial\n" + ok)
        _fr(root, "FR-004-story-open", "stereotype: agile\nlevel: story\nparent: [\"[[FR-103-partial]]\"]\n")
    r = _lint_copy(setup)
    assert "Traceback" not in r.stderr, r.stderr
    out = r.stdout
    assert "FR-101-done" not in out, out
    assert "FR-102-claims-done.md: delivery implemented, but refining story FR-002-story-unchecked is without delivery" in out, out
    assert "FR-102-claims-done.md: delivery implemented, but refining FR-003-feature-empty has no stories" in out, out
    assert "FR-103-partial" not in out, out


def test_use_case_delivery_ignores_withdrawn_stories_and_resolves_path_links():
    ok = "delivery-checked: 2026-10-28T10:00:00+01:00\n"
    uc = ("stereotype: use-case\nlevel: sea\nprimary-actor: \"[[STK-001-x]]\"\n"
          "use-case-scope: \"[[BB-001-x]]\"\n")
    def setup(root):
        _fr(root, "FR-101-done", uc + "delivery: implemented\n" + ok)
        _fr(root, "FR-001-story-done", "stereotype: agile\nlevel: story\nparent: [\"[[FR-101-done]]\"]\n"
                                      "delivery: implemented\n" + ok)
        _fr(root, "FR-002-story-withdrawn", "stereotype: agile\nlevel: story\nstatus: deprecated\n"
                                          "parent: [\"[[FR-101-done]]\"]\ndelivery: removed\n" + ok)
        _fr(root, "FR-103-live-removed", uc + "delivery: implemented\n" + ok)
        _fr(root, "FR-004-story-removed-but-valid", "stereotype: agile\nlevel: story\nstatus: accepted\n"
                                                    "parent: [\"[[FR-103-live-removed]]\"]\ndelivery: removed\n" + ok)
        _fr(root, "FR-102-pathy", uc + "delivery: implemented\n" + ok)
        _fr(root, "FR-003-story-unchecked", "stereotype: agile\nlevel: story\n"
                                           "parent: [\"[[sys42/spec/wiki/functional-requirements/FR-102-pathy|x]]\"]\n")
    r = _lint_copy(setup)
    assert "Traceback" not in r.stderr, r.stderr
    assert "FR-101-done" not in r.stdout, r.stdout
    assert "FR-103-live-removed.md: delivery implemented, but refining story FR-004-story-removed-but-valid is removed" in r.stdout, r.stdout
    assert "FR-102-pathy.md: delivery implemented, but refining story FR-003-story-unchecked" in r.stdout, r.stdout



def test_diagram_pages_hold_one_block_in_their_syntax():
    def page(root, name, fields, body):
        (root / "sys42" / "spec" / "wiki" / "diagrams" / f"{name}.md").write_text(
            f"---\nid: {name[:7]}\ntype: diagram\ntitle: x\n{fields}---\n\n# x\n\n{body}", encoding="utf-8")

    uml = "```plantuml\n@startuml\nstart\nstop\n@enduml\n```\n"
    mmd = "```mermaid\nflowchart LR\n  a --> b\n```\n"

    def setup(root):
        (root / "sys42" / "spec" / "wiki" / "diagrams").mkdir(parents=True)
        (root / "sys42" / "spec" / "wiki" / "stakeholders").mkdir(parents=True)
        (root / "sys42" / "spec" / "wiki" / "stakeholders" / "STK-001-x.md").write_text("---\nid: STK-001\n---\n", encoding="utf-8")
        ok = 'diagram-type: activity\nsyntax: plantuml\nshows: ["[[STK-001-x]]"]\n'
        page(root, "DIA-001-ok", ok, uml)
        page(root, "ACT-001-old-prefix", ok, "Some text.\n\n" + uml + "\n```yaml\nnot: a diagram\n```\n")
        page(root, "DIA-002-two-blocks", ok, uml + mmd)
        page(root, "DIA-003-wrong-language", ok, mmd)
        page(root, "DIA-004-no-block", ok, "Only prose.\n")
        page(root, "DIA-005-bad-values", "diagram-type: picture\nsyntax: svg\n", uml)
        page(root, "DIA-006-missing-target", 'diagram-type: state\nsyntax: plantuml\nshows: ["[[FR-999-gone]]"]\n', uml)
        page(root, "DIA-007-actors", ok + "actors: []\n", uml)
        page(root, "XYZ-001-wrong-prefix", ok, uml)
    r = _lint_copy(setup)
    assert "Traceback" not in r.stderr, r.stderr
    out = r.stdout
    assert "DIA-001-ok" not in out, out
    assert "ACT-001-old-prefix" not in out, out
    assert "DIA-002-two-blocks.md: needs exactly one diagram block (plantuml or mermaid), found 2" in out, out
    assert "DIA-003-wrong-language.md: the diagram block is mermaid, but syntax says plantuml" in out, out
    assert "DIA-004-no-block.md: needs exactly one diagram block (plantuml or mermaid), found 0" in out, out
    assert "DIA-005-bad-values.md: diagram-type picture is not one of" in out, out
    assert "DIA-005-bad-values.md: syntax svg is not one of plantuml, mermaid" in out, out
    assert "DIA-006-missing-target.md: shows FR-999-gone, which is no page" in out, out
    assert "DIA-007-actors.md: field actors is not declared by diagram" in out, out
    assert "XYZ-001-wrong-prefix.md: ID and filename must use the prefix DIA or ACT" in out, out


def test_shipped_metamodel_pages_cite_no_decisions_or_requirements():
    """A derived project numbers its own DRs and FRs, so a shipped metamodel
    page cites none of meta's (meta#140, decision 4). ADR-0012 is no citation."""
    def setup(root):
        p = root / "sys42" / "method" / "metamodel" / "types" / "type.issue.md"
        p.write_text(p.read_text(encoding="utf-8") + "\nSee DR-003 and FR-005, not ADR-0012.\n", encoding="utf-8")
    r = _lint_copy(setup)
    assert "Traceback" not in r.stderr, r.stderr
    assert "type.issue.md" in r.stdout and "cites DR-003" in r.stdout, r.stdout
    assert "cites FR-005" in r.stdout, r.stdout
    assert "ADR-0012" not in r.stdout, r.stdout


def test_keys_from_before_metamodel_0_6_are_findings():
    """meta#140: removed and renamed keys are named with what replaced them."""
    def setup(root):
        t = root / "sys42" / "method" / "metamodel" / "types" / "type.goal.md"
        t.write_text(t.read_text(encoding="utf-8").replace("\nprefix: GOAL\n", "\nprefix: GOAL\nblock: R1\nnaming: x\n"), encoding="utf-8")
        p = root / "sys42" / "method" / "metamodel" / "projections" / "projection.goal-tree.md"
        p.write_text(p.read_text(encoding="utf-8").replace("\noutput: tree\n", "\noutput: tree\nstored: false\n"), encoding="utf-8")
        r = root / "sys42" / "method" / "metamodel" / "rules" / "rule.fr-traces-to-goal.md"
        r.write_text(r.read_text(encoding="utf-8").replace("applies-to:", "applies_to:"), encoding="utf-8")
    r = _lint_copy(setup)
    assert "Traceback" not in r.stderr, r.stderr
    assert "type.goal.md: block is gone" in r.stdout, r.stdout
    assert "type.goal.md: naming is gone" in r.stdout, r.stdout
    assert "projection.goal-tree.md: stored is gone" in r.stdout, r.stdout
    assert "rule.fr-traces-to-goal.md: applies_to is now applies-to" in r.stdout, r.stdout


def test_a_projection_names_its_shape_not_a_format():
    """meta#97: `output` says what a projection shows, never how a tool draws it."""
    def setup(root):
        p = root / "sys42" / "method" / "metamodel" / "projections" / "projection.goal-tree.md"
        p.write_text(p.read_text(encoding="utf-8").replace("\noutput: tree\n", "\noutput: mermaid\n"), encoding="utf-8")
    r = _lint_copy(setup)
    assert "Traceback" not in r.stderr, r.stderr
    assert "projection.goal-tree.md: output mermaid is no shape" in r.stdout, r.stdout


def test_quality_requirements_name_q42_dimensions():
    """meta#35: Q42 dimensions, one or more, replace the ISO 25010 attribute."""
    def setup(root):
        qr = root / "sys42" / "spec" / "wiki" / "quality-requirements"
        qr.mkdir(parents=True)
        head = "---\nid: {id}\ntype: quality-requirement\ntitle: x\n{extra}---\n"
        (qr / "QR-001-ok.md").write_text(head.format(id="QR-001", extra="dimensions: [usable, secure]\n"), encoding="utf-8")
        (qr / "QR-002-iso.md").write_text(head.format(id="QR-002", extra="attribute: usability\n"), encoding="utf-8")
        (qr / "QR-003-unknown.md").write_text(head.format(id="QR-003", extra="dimensions: [fast]\n"), encoding="utf-8")
    r = _lint_copy(setup)
    assert "Traceback" not in r.stderr, r.stderr
    out = r.stdout
    assert "QR-002-iso.md: attribute is replaced by dimensions (Q42)" in out, out
    assert "QR-002-iso.md: dimensions must name one or more Q42 dimensions" in out, out
    assert "QR-003-unknown.md: dimension fast is not one of reliable" in out, out
    assert "QR-001-ok" not in out, out


def test_resource_pages_accept_budget_deadline_team_and_unquantified_funding():
    def setup(root):
        _page(root, "sys42/spec/wiki/stakeholders", "STK-001-owner", "stakeholder")
        _page(root, "sys42/spec/wiki/resources", "RES-001-budget", "resource",
              "kind: budget\namount: 120000\nunit: EUR\n"
              "available: {from: 2027-01-01, until: 2027-06-30}\nmembers: []\n")
        _page(root, "sys42/spec/wiki/resources", "RES-002-deadline", "resource",
              "kind: time\navailable: {until: 2027-06-30}\n")
        _page(root, "sys42/spec/wiki/resources", "RES-003-team", "resource",
              'kind: team\namount: 2.5\nunit: FTE\navailable: {from: 2027-03-01}\n'
              'members: ["[[STK-001-owner]]"]\n')
        _page(root, "sys42/spec/wiki/resources", "RES-004-funding", "resource",
              "kind: budget\namount:\nunit:\navailable: {}\nmembers: []\n")

    result = _lint_copy(setup)
    assert "sys42/spec/wiki/resources/" not in result.stdout, result.stdout
    assert "Traceback" not in result.stderr, result.stderr


def test_resource_pages_reject_invalid_fields_and_member_links():
    def setup(root):
        _page(root, "sys42/spec/wiki/resources", "RES-001-missing-kind", "resource")
        _page(root, "sys42/spec/wiki/resources", "RES-002-bad-kind", "resource", "kind: staff\n")
        _page(root, "sys42/spec/wiki/resources", "RES-003-amount-only", "resource", "kind: budget\namount: 0\n")
        _page(root, "sys42/spec/wiki/resources", "RES-004-unit-only", "resource", "kind: budget\nunit: EUR\n")
        _page(root, "sys42/spec/wiki/resources", "RES-005-not-number", "resource", 'kind: budget\namount: "120,000"\nunit: EUR\n')
        _page(root, "sys42/spec/wiki/resources", "RES-006-bad-date-keys", "resource", "kind: time\navailable: {end: 2027-06-30}\n")
        _page(root, "sys42/spec/wiki/resources", "RES-007-bad-date-value", "resource", "kind: time\navailable: {until: June}\n")
        _page(root, "sys42/spec/wiki/stakeholders", "STK-001-owner", "stakeholder")
        _page(root, "sys42/spec/wiki/resources", "RES-008-non-team", "resource",
              'kind: budget\nmembers: ["[[STK-001-owner]]"]\n')
        _page(root, "sys42/spec/wiki/resources", "RES-009-wrong-member", "resource",
              'kind: team\nmembers: ["[[RES-008-non-team]]", "[[STK-002-missing]]", Alice]\n')

    result = _lint_copy(setup)
    assert "Traceback" not in result.stderr, result.stderr
    for name, finding in (
        ("RES-001-missing-kind", "required field kind is missing or empty"),
        ("RES-002-bad-kind", "kind staff is not one of"),
        ("RES-003-amount-only", "amount and unit must be recorded together"),
        ("RES-004-unit-only", "amount and unit must be recorded together"),
        ("RES-005-not-number", "amount must be a finite number"),
        ("RES-006-bad-date-keys", "available must be a map with only from and until keys"),
        ("RES-007-bad-date-value", "available.until must be a date in YYYY-MM-DD format"),
        ("RES-008-non-team", "only a team can have members"),
        ("RES-009-wrong-member", "members links RES-008-non-team (resource); relation members allows stakeholder"),
        ("RES-009-wrong-member", "member STK-002-missing does not name an existing wiki page"),
        ("RES-009-wrong-member", "member Alice is not a wikilink"),
    ):
        assert f"{name}.md: {finding}" in result.stdout, result.stdout


def _roadmap_fixtures(root):
    for folder in (REPO / "sys42" / "spec" / "wiki").iterdir():
        if folder.is_dir():
            (root / "sys42" / "spec" / "wiki" / folder.name).mkdir(exist_ok=True)
    (root / "sys42/spec/archive/sources").mkdir(parents=True)
    (root / "sys42/sys42.yaml").write_text("language: en\n", encoding="utf-8")
    _page(root, "sys42/spec/wiki/stakeholders", "STK-001-owner", "stakeholder")
    _page(root, "sys42/spec/wiki/building-blocks", "BB-001-system", "building-block")
    _page(root, "sys42/spec/wiki/resources", "RES-001-team", "resource", "kind: team\n")
    _page(root, "sys42/spec/wiki/resources", "RES-002-budget", "resource", "kind: budget\n")
    _fr(root, "FR-001-use-case", 'stereotype: use-case\nlevel: sea\nprimary-actor: "[[STK-001-owner]]"\n'
        'use-case-scope: "[[BB-001-system]]"\n')
    use_case = root / "sys42/spec/wiki/functional-requirements/FR-001-use-case.md"
    use_case.write_text(use_case.read_text(encoding="utf-8") +
                        "\n## Main flow\n\n1. The user orders a product.\n\n"
                        "## Extensions\n\n- *1a.* Ordering fails.\n  - *1a1.* A nested branch.\n", encoding="utf-8")
    (root / "sys42/custom/stereotypes/stereotype.functional-requirement.scenario.md").write_text(
        "---\ntype: metamodel\nconstruct: stereotype\nname: scenario\nextends: functional-requirement\n"
        "levels: [requirement]\nimplementable-levels: [requirement]\nfields: []\n---\n", encoding="utf-8")
    (root / "sys42/custom/templates/en/template.functional-requirement.scenario.md").write_text(
        "# {{title}}\n\n<!-- levels: requirement -->\n\nA project requirement.\n", encoding="utf-8")
    _fr(root, "FR-002-scenario", "stereotype: scenario\nlevel: requirement\n")
    _fr(root, "FR-003-epic", "stereotype: agile\nlevel: epic\n")
    _fr(root, "FR-004-prose", "stereotype: prose\nlevel: requirement\n")
    _fr(root, "FR-005-ears", "stereotype: ears\nlevel: requirement\n")
    _fr(root, "FR-006-story", "stereotype: agile\nlevel: story\n")


def test_roadmap_accepts_disjoint_slices_and_whole_custom_requirements():
    def setup(root):
        _roadmap_fixtures(root)
        _page(root, "sys42/spec/wiki/roadmap", "RDM-001-main", "roadmap-entry",
              'kind: release\nrelease-key: v1.0\ntarget-date: 2027-06\nresponsible: "[[RES-001-team]]"\n'
              'targets: [{to: "[[FR-001-use-case]]", slice: main}]\nuses: ["[[RES-002-budget]]"]\n')
        _page(root, "sys42/spec/wiki/roadmap", "RDM-002-extension", "roadmap-entry",
              'kind: release\nrelease-key: v1.1\ntarget-date: 2027-Q3\n'
              'targets: [{to: "[[FR-001-use-case]]", slice: 1a}, {to: "[[FR-002-scenario]]"}, '
              '{to: "[[FR-004-prose]]"}, {to: "[[FR-005-ears]]"}, {to: "[[FR-006-story]]"}]\n')
        _page(root, "sys42/spec/wiki/roadmap", "RDM-003-deliverable", "roadmap-entry",
              'kind: deliverable\nresponsible: "[[STK-001-owner]]"\ntargets: [{to: "[[BB-001-system]]"}]\n')
        _page(root, "sys42/spec/wiki/roadmap", "RDM-004-plan", "roadmap-entry",
              'kind: deliverable\ntargets: [{to: "[[FR-003-epic]]"}, {to: "[[FR-002-scenario]]"}]\n')
        # Models filled an outlook with any requirement, because the field had to have one.
        _page(root, "sys42/spec/wiki/roadmap", "RDM-005-outlook", "roadmap-entry", "kind: release\nrelease-key: v2\ntargets: []\n")
        _page(root, "sys42/spec/wiki/roadmap", "RDM-006-empty", "roadmap-entry", "kind: release\nrelease-key: v3\ntargets:\n")

    result = _lint_copy(setup)
    assert result.returncode == 0, result.stdout + result.stderr


def test_roadmap_reports_overlap_and_invalid_release_targets():
    def setup(root):
        _roadmap_fixtures(root)
        for number, scope in enumerate((", slice: main", "", ", slice: 1a1", ", slice: 3c"), start=1):
            _page(root, "sys42/spec/wiki/roadmap", f"RDM-00{number}-release", "roadmap-entry",
                  f'kind: release\nrelease-key: v{number}\ntargets: [{{to: "[[FR-001-use-case]]"{scope}}}]\n')
        _page(root, "sys42/spec/wiki/roadmap", "RDM-005-bad", "roadmap-entry",
              'kind: release\nrelease-key: v2\ntarget-date: "2027-02-29"\nresponsible: "[[RES-002-budget]]"\n'
              'targets: [{to: "[[FR-003-epic]]"}, {to: "[[FR-002-scenario]]", slice: main}, '
              '{to: "[[BB-001-system]]"}]\nuses: ["[[BB-001-system]]"]\n')
        _page(root, "sys42/spec/wiki/roadmap", "RDM-006-invalid-yaml-date", "roadmap-entry",
              'kind: deliverable\ntarget-date: 2027-02-29\ntargets: [{to: "[[FR-003-epic]]"}]\n')
        _page(root, "sys42/spec/wiki/roadmap", "RDM-007-repeated-slice", "roadmap-entry",
              'kind: release\nrelease-key: v7\ntargets: [{to: "[[FR-001-use-case]]", slice: main}]\n')
        _page(root, "sys42/spec/wiki/roadmap", "RDM-008-repeated-whole", "roadmap-entry",
              'kind: release\nrelease-key: v8\ntargets: [{to: "[[FR-001-use-case]]"}]\n')
        _page(root, "sys42/spec/wiki/roadmap", "RDM-009-no-release", "roadmap-entry", "kind: deliverable\ntargets: []\n")
        _page(root, "sys42/spec/wiki/roadmap", "RDM-010-no-list", "roadmap-entry", "kind: release\nrelease-key: v10\ntargets: false\n")

    result = _lint_copy(setup)
    assert result.returncode == 1, result.stdout + result.stderr
    assert "Traceback" not in result.stderr, result.stderr
    for finding in (
        "FR-001-use-case: overlapping scope (main, whole) in releases v1 and v2",
        "RDM-009-no-release.md: targets must list at least one",
        "RDM-010-no-list.md: targets must list at least one",
        "FR-001-use-case: overlapping scope (main, main) in releases v1 and v7",
        "FR-001-use-case: overlapping scope (whole, whole) in releases v2 and v8",
        "slice 1a1 does not exist",
        "slice 3c does not exist",
        "duplicate release-key v2",
        "target-date must name a valid date or period",
        # Python versions word the invalid calendar date differently.
        "RDM-006-invalid-yaml-date.md:",
        "responsible must link an existing stakeholder or team resource",
        "uses must list links to existing resources",
        "requirement level is not directly implementable",
        "stereotype does not define a supported slice format",
        "targets must refer to requirements or to building blocks, using one type per entry",
    ):
        assert finding in result.stdout, result.stdout


def test_two_pages_never_share_an_id():
    """ISS-017: parallel branches can take the same number under different
    slugs. Git stays silent, the lint does not."""
    def setup(root):
        _fr(root, "FR-001-checkout", "stereotype: agile\nlevel: story\n")
        _fr(root, "FR-001-living-spec", "stereotype: agile\nlevel: story\n")
        _fr(root, "FR-002-ok", "stereotype: agile\nlevel: story\n")
    r = _lint_copy(setup)
    assert "Traceback" not in r.stderr, r.stderr
    assert ("FR-001-living-spec.md: duplicate ID FR-001, also "
            "sys42/spec/wiki/functional-requirements/FR-001-checkout.md") in r.stdout, r.stdout
    assert "FR-002-ok" not in r.stdout, r.stdout



def test_an_id_has_the_prefix_of_its_type():
    def setup(root):
        _fr(root, "FR-001-ok", "stereotype: agile\nlevel: story\n")
        folder = root / "sys42" / "spec" / "wiki" / "external-interfaces"
        folder.mkdir(parents=True)
        for stem in ("EXT-001-payment", "EIF-002-ok"):
            (folder / f"{stem}.md").write_text(
                f"---\nid: {stem[:7]}\ntype: external-interface\ntitle: x\n---\n", encoding="utf-8")
    out = _lint_copy(setup).stdout
    assert "EXT-001-payment.md: ID EXT-001 must use the prefix EIF" in out, out
    assert "EIF-002-ok.md: ID" not in out and "FR-001-ok.md: ID" not in out, out


def test_a_resource_drives_a_decision_but_not_a_building_block():
    def setup(root):
        for folder, stem, head in (
                ("resources", "RES-001-hour", "type: resource\nkind: time\n"),
                ("decisions", "DR-001-sqlite", 'type: decision-record\ndrivers: ["[[RES-001-hour]]"]\n'),
                ("solution-strategy", "SOL-001-shop", 'type: solution-strategy\ndrivers: ["[[RES-001-hour]]"]\n'),
                ("building-blocks", "BB-001-shop", 'type: building-block\ndrivers: ["[[RES-001-hour]]"]\n')):
            path = root / "sys42" / "spec" / "wiki" / folder / f"{stem}.md"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(f"---\nid: {stem.rsplit('-', 1)[0]}\ntitle: x\n{head}---\n", encoding="utf-8")
    out = _lint_copy(setup).stdout
    assert "BB-001-shop.md: drivers links RES-001-hour (resource)" in out, out
    assert "DR-001-sqlite.md: drivers" not in out and "SOL-001-shop.md: drivers" not in out, out


def test_translations_map_language_codes_to_text():
    """meta#143: the title in other languages, keyed by ISO 639-1 code."""
    def setup(root):
        dt = root / "sys42" / "spec" / "wiki" / "domain-terms"
        dt.mkdir(parents=True)
        head = "---\nid: {id}\ntype: domain-term\ntitle: x\n{extra}---\n"
        cases = {"DT-001-ok": "translations: {de: Schulungsanbieter, fr: Organisme}\n",
                 "DT-002-list": "translations: [Schulungsanbieter]\n",
                 "DT-003-code": "translations: {german: Schulungsanbieter}\n",
                 "DT-004-empty": "translations: {de: ''}\n",
                 "DT-005-none": "translations: {}\n",
                 "DT-006-made-up": "translations: {zz: Schulungsanbieter}\n",
                 "DT-007-norwegian": "translations: {no: Kursleverandør, nb: Kursleverandør}\n",
                 "DT-008-quoted": "translations: {'no': Kursleverandør}\n"}
        for i, (stem, extra) in enumerate(cases.items(), 1):
            (dt / f"{stem}.md").write_text(head.format(id=f"DT-00{i}", extra=extra), encoding="utf-8")
        _fr(root, "FR-001-ok", "stereotype: agile\nlevel: story\ntranslations: {de: Kasse}\n")
    r = _lint_copy(setup)
    assert "Traceback" not in r.stderr, r.stderr
    out = r.stdout
    assert "DT-002-list.md: translations must map language codes to text" in out, out
    assert "DT-003-code.md: translations key german is not a two-letter language code" in out, out
    assert "DT-004-empty.md: translations.de must be non-empty text" in out, out
    assert "DT-006-made-up.md: translations key zz is not a two-letter language code" in out, out
    assert "DT-007-norwegian.md: translations key is false: quote Norwegian as 'no'" in out, out
    for ok in ("DT-001-ok", "DT-005-none", "DT-008-quoted", "FR-001-ok"):
        assert ok not in out, out


def test_metamodel_translations_are_checked_too():
    """meta#65: a type page's and a framework section's translations keys are ISO 639-1 codes."""
    def setup(root):
        t = root / "sys42" / "method" / "metamodel" / "types" / "type.goal.md"
        t.write_text(t.read_text(encoding="utf-8").replace("translations: {de: Ziel}", "translations: {zz: Ziel}"),
                     encoding="utf-8")
        f = root / "sys42" / "method" / "metamodel" / "frameworks" / "framework.req42.md"
        f.write_text(f.read_text(encoding="utf-8").replace('translations: {de: "Visionen und Ziele"}',
                                                          'translations: {no: "Visjoner og mål"}'), encoding="utf-8")
    r = _lint_copy(setup)
    assert "Traceback" not in r.stderr, r.stderr
    assert "type.goal.md: translations key zz is not a two-letter language code" in r.stdout, r.stdout
    assert "framework.req42.md section R1: translations key is false" in r.stdout, r.stdout


def test_wiki_yaml_names_the_project_language():
    """meta#65: the project language is set, as an ISO 639-1 code."""
    for line, finding in (("", "sys42/sys42.yaml: names no project language"),
                          ("language: zz\n", "sys42/sys42.yaml: language zz is not a two-letter language code"),
                          ("language: no\n", "sys42/sys42.yaml: language is false: quote Norwegian as 'no'"),
                          ("language: de\n", None), ("language: 'no'\n", None)):
        r = _lint_copy(lambda root: (root / "sys42" / "sys42.yaml").write_text(
            f'system_name: "x"\n{line}', encoding="utf-8"))
        assert "Traceback" not in r.stderr, r.stderr
        if finding:
            assert finding in r.stdout, (line, r.stdout)
        else:
            assert "sys42/sys42.yaml" not in r.stdout, (line, r.stdout)


def test_code_in_a_template_is_no_placeholder():
    def setup(root):
        t = root / "sys42" / "method" / "templates" / "en" / "template.constraint.md"
        t.write_text(t.read_text(encoding="utf-8")
                     + '\n```json\n{"a": {"b": 1}}\n```\n\nInline `{"x": {"y": 2}}` too, ``{"z": {"w": `3`}}``, and `{"a":\n{"b": 4}}` over two lines.\n',
                     encoding="utf-8")
    r = _lint_copy(setup)
    assert "nested placeholder" not in r.stdout, r.stdout


_STORY = "stereotype: agile\nlevel: story\n"


def test_a_link_points_at_a_type_its_relation_allows():
    # meta#154: a relation's pairings are a rule for every page. `goal`
    # connects a functional requirement to a goal, so a stakeholder is a finding.
    def setup(root):
        _page(root, "sys42/spec/wiki/goals", "GOAL-001-x", "goal", "stereotype: vision\n")
        _page(root, "sys42/spec/wiki/stakeholders", "STK-001-x", "stakeholder")
        _fr(root, "FR-001-goal-ok", _STORY + 'goal: ["[[GOAL-001-x]]", "[[sys42/spec/wiki/goals/GOAL-001-x|the goal]]"]\n')
        _fr(root, "FR-002-goal-wrong", _STORY + 'goal: ["[[GOAL-001-x]]", "[[STK-001-x]]"]\n')
        _fr(root, "FR-003-path-and-label", _STORY + 'goal: ["[[sys42/spec/wiki/stakeholders/STK-001-x|someone]]"]\n')
    r = _lint_copy(setup)
    assert "Traceback" not in r.stderr, r.stderr
    out = r.stdout
    assert ("sys42/spec/wiki/functional-requirements/FR-002-goal-wrong.md: goal links STK-001-x (stakeholder); "
            "relation goal allows goal") in out, out
    assert "FR-003-path-and-label.md: goal links STK-001-x (stakeholder)" in out, out
    assert "FR-001-goal-ok" not in out, out
    assert "links GOAL-001-x" not in out, out


def test_a_source_entry_that_is_no_wikilink_is_flagged():
    def setup(root):
        _page(root, "sys42/spec/archive/sources", "SRC-001-x", "source")
        _fr(root, "FR-001-ok", _STORY + 'sources: ["[[SRC-001-x]]"]\n')
        _fr(root, "FR-002-bare", _STORY + "sources: [SRC-001]\n")
    r = _lint_copy(setup)
    assert "Traceback" not in r.stderr, r.stderr
    out = r.stdout
    assert "FR-002-bare.md: sources entry SRC-001 is not a wikilink" in out, out
    assert "FR-001-ok" not in out, out


def test_a_template_placeholder_left_on_a_page_is_flagged():
    # A Bootstrap left the stakeholder template's `[[FR-...]]` in STK-001.
    # The templates under sys42/method/templates/, copied by _lint_copy, keep
    # theirs; code and frontmatter flow maps are literal text.
    stk = "sys42/spec/wiki/stakeholders"

    def setup(root):
        _page(root, stk, "STK-001-link", "stakeholder")
        _page(root, stk, "STK-002-brace", "stakeholder")
        _page(root, stk, "STK-003-ok", "stakeholder", "translations: {de: Kundin}\n")
        for name, body in (("STK-001-link", "## Interactions\n\n- Uses [[FR-...]] and [[GOAL-…]].\n"),
                           ("STK-002-brace", "{Who they are, in one sentence.}\n"),
                           ("STK-003-ok", "The template writes `[[STK-...]]` and `{title}`:\n\n"
                                          "```\n[[FR-...]] {x}\n```\n")):
            with (root / stk / f"{name}.md").open("a", encoding="utf-8") as f:
                f.write("\n" + body)
    r = _lint_copy(setup)
    assert "Traceback" not in r.stderr, r.stderr
    out = r.stdout
    assert "STK-001-link.md: template placeholder link [[FR-...]] left on the page" in out, out
    assert "STK-001-link.md: template placeholder link [[GOAL-…]] left on the page" in out, out
    assert "STK-002-brace.md: template placeholder {Who they are, in one sentence.} left on the page" in out, out
    assert "STK-003-ok" not in out, out
    assert "templates/" not in out, out


def test_a_relation_names_a_page_only_by_wikilink():
    # A Capture wrote `drivers: [FR-001]` on every page: the dashboard followed none of them.
    def setup(root):
        _page(root, "sys42/spec/wiki/stakeholders", "STK-001-owner", "stakeholder")
        _page(root, "sys42/spec/wiki/goals", "GOAL-001-bare", "goal",
              "stereotype: objective\nbeneficiary: [STK-001]\nrelated: [STK-001, STK-999]\n")
        _page(root, "sys42/spec/wiki/issues", "ISS-001-unquoted", "issue", "raised-by: agent\nowner: [[STK-001-owner]]\n")
        _page(root, "sys42/spec/wiki/issues", "ISS-002-ok", "issue", 'raised-by: agent\nowner: "[[STK-001-owner]]"\n')
    r = _lint_copy(setup)
    assert "Traceback" not in r.stderr, r.stderr
    out = r.stdout
    assert ('GOAL-001-bare.md: not a wikilink, write each in quotes and double brackets: '
            'STK-001 in ') in out, out
    assert '→ "[[STK-001-owner]]"; STK-999 in related → "[[<file name>]]"' in out, out
    assert out.count("GOAL-001-bare.md: not a wikilink") == 1, out
    assert 'ISS-001-unquoted.md: not a wikilink' in out, out
    assert "ISS-002-ok" not in out, out


def test_page_text_links_pages_by_wikilink_and_names_its_numbers():
    con, qr = "sys42/spec/wiki/constraints", "sys42/spec/wiki/quality-requirements"
    bodies = {
        (con, "CON-001-link"): "See [CON-002](../constraints/CON-002-ok.md#Scope).\n",
        (con, "CON-002-ok"): "See [the docs](https://example.org/a.md), [below](#Scope), `[x](y.md)` and\n"
                             "[[CON-001-link]], [the original](../../archive/captured/brief.md), [the guide](../../../../docs/guide.md).\n"
                             "Radiator X 10 minutes away, an X-ray, 5 minutes, 4X%.\n",
        (qr, "QR-001-open"): "Someone orders in under X minutes, in XX % of the cases.\n",
        (qr, "QR-002-de"): "Die Seite l\u00e4dt in unter X Sekunden.\n",
    }

    def setup(root):
        for (folder, name), body in bodies.items():
            _page(root, folder, name, "constraint" if folder == con else "quality-requirement", "dimensions: [usable]\n" if folder == qr else "")
            with (root / folder / f"{name}.md").open("a", encoding="utf-8") as f:
                f.write("\n" + body)
    r = _lint_copy(setup)
    assert "Traceback" not in r.stderr, r.stderr
    out = r.stdout
    assert "CON-001-link.md: Markdown link to ../constraints/CON-002-ok.md" in out and "[[CON-002-ok]]" in out, out
    assert 'QR-001-open.md: "X minutes" has no number yet' in out and 'QR-001-open.md: "XX %"' in out, out
    assert 'QR-002-de.md: "X Sekunden" has no number yet' in out, out
    assert "CON-002-ok.md:" not in out, out


def test_frontmatter_stands_once_and_sources_are_quoted():
    wiki = "sys42/spec/wiki/constraints"

    def setup(root):
        for name in ("CON-001-twice", "CON-002-unquoted", "CON-003-ok"):
            _page(root, wiki, name, "constraint")
        page = root / wiki / "CON-001-twice.md"
        text = page.read_text(encoding="utf-8")
        page.write_text(text[:text.index("\n---", 3) + 5] + text, encoding="utf-8")
        page = root / wiki / "CON-002-unquoted.md"
        text = page.read_text(encoding="utf-8")
        text = "\n".join(l for l in text.splitlines() if not l.startswith("sources:"))
        page.write_text(text.replace("---\n", "---\nsources: [ [[SRC-001-x.md]] ]\n", 1) + "\n", encoding="utf-8")
    r = _lint_copy(setup)
    assert "Traceback" not in r.stderr, r.stderr
    out = r.stdout
    assert "CON-001-twice.md: the frontmatter stands on the page twice" in out, out
    assert 'CON-002-unquoted.md: sources entry SRC-001-x.md has no quotes; write "[[SRC-001-x]]"' in out, out
    assert "CON-003-ok" not in out, out


def test_source_records_name_an_unchanged_original():
    src, captured = "sys42/spec/archive/sources", "sys42/spec/archive/captured"
    good = hashlib.sha256(b"one\ntwo\n").hexdigest()

    def setup(root):
        (root / captured).mkdir(parents=True)
        (root / captured / "a.md").write_bytes(b"one\ntwo\n")
        (root / captured / "crlf.md").write_bytes(b"one\r\ntwo\r\n")
        (root / captured / "folder").mkdir()
        for name, extra in (("SRC-001-ok", f"origin: archive/captured/a.md\nsha256: {good}\n"),
                            ("SRC-002-ok-crlf", f"origin: sys42/spec/archive/captured/crlf.md\nsha256: {good}\n"),
                            ("SRC-003-ok-url", "origin: https://example.org/inbox/x.md\nsha256: n/a\n"),
                            ("SRC-004-ok-folder", "origin: archive/captured/folder/\n"),
                            ("SRC-005-gone", f"origin: sys42/spec/inbox/a.md\nsha256: {good}\n"),
                            ("SRC-006-changed", f"origin: archive/captured/a.md\nsha256: {'a' * 64}\n"),
                            ("SRC-007-broken", 'captured-pages: ["[[CON-001-x, "[[CON-002-x]]"]\n')):
            _page(root, src, name, "source", extra)
        (root / src / "interview.md").write_text("The original.\n", encoding="utf-8")
        (root / "secret.md").write_bytes(b"outside")
        (root / captured / "link.md").symlink_to(root / "secret.md")
        (root / captured / "a.bin").write_bytes(b"\0one\r\n")
        binary = hashlib.sha256(b"\0one\n").hexdigest()
        _page(root, src, "SRC-008-up", "source", f"origin: archive/captured/../../../../secret.md\nsha256: {'a' * 64}\n")
        _page(root, src, "SRC-009-symlink", "source", f"origin: archive/captured/link.md\nsha256: {'a' * 64}\n")
        _page(root, src, "SRC-010-binary", "source", f"origin: archive/captured/a.bin\nsha256: {binary}\n")
        _page(root, src, "SRC-013-empty", "source", "origin: archive/captured/a.md\nsha256:\n")
        _page(root, src, "SRC-014-short", "source", "origin: archive/captured/a.md\nsha256: abc123\n")
        (root / src / "SRC-011-none.md").write_text("Only text.\n", encoding="utf-8")
        (root / src / "SRC-012-open.md").write_text("---\nid: SRC-012\ntype: source\n\nText.\n", encoding="utf-8")
    r = _lint_copy(setup)
    assert "Traceback" not in r.stderr, r.stderr
    out = r.stdout
    assert "SRC-005-gone.md: origin sys42/spec/inbox/a.md does not exist" in out, out
    assert "SRC-006-changed.md: the original archive/captured/a.md has changed" in out, out
    assert "SRC-007-broken.md: YAML error" in out, out
    assert "interview.md: no source record" in out, out
    for name in ("SRC-008-up", "SRC-009-symlink"):
        assert f"{name}.md: origin" in out and "leads out of the archive" in out, out
        assert f"{name}.md: the original" not in out, out
    assert "SRC-010-binary.md: the original archive/captured/a.bin has changed" in out, out
    for name in ("SRC-013-empty", "SRC-014-short"):
        assert f"{name}.md: sha256 is missing or malformed" in out, out
    for name in ("SRC-011-none", "SRC-012-open"):
        assert out.count(f"{name}.md: no frontmatter") == 1, out
    assert "-ok" not in out, out


def test_a_source_record_keeps_no_empty_section():
    src = "sys42/spec/archive/sources"

    def setup(root):
        for name, body in (("SRC-001-empty", "One line.\n\n## Closing round\n\n## Decisions in the opening round\n- x\n"),
                           ("SRC-002-placeholder", "One line.\n\n## Closing round\n1. {question} \u2192 {answer}\n"),
                           ("SRC-003-ok", "One line.\n\n## Closing round\n1. Who? \u2192 Georg\n"),
                           ("SRC-004-left-out", "One line.\n"),
                           ("SRC-005-code", "One line.\n\n## Closing round\n`make test {x}`\n\n"
                                            "## Decisions in the opening round\n```\nrun\n```\n"),
                           ("SRC-006-comment", "One line.\n\n## Closing round\n<!-- one line\neach -->\n"),
                           ("SRC-007-ok-comment", "One line.\n\n## Closing round\n<!-- x -->\n1. Who? \u2192 Georg\n")):
            _page(root, src, name, "source")
            with (root / src / f"{name}.md").open("a", encoding="utf-8") as f:
                f.write("\n" + body)
    r = _lint_copy(setup)
    assert "Traceback" not in r.stderr, r.stderr
    out = r.stdout
    assert 'SRC-001-empty.md: section "Closing round" is empty' in out, out
    assert "SRC-002-placeholder.md: template placeholder {question}" in out, out
    assert 'SRC-006-comment.md: section "Closing round" is empty' in out, out
    assert "-ok" not in out and "SRC-004-left-out" not in out and "SRC-005" not in out, out


def test_the_folder_of_the_source_records_holds_only_records():
    src = "sys42/spec/archive/sources"

    def setup(root):
        _page(root, src, "SRC-001-ok", "source")
        for name in ("notes.txt", "offer.pdf", "SRC-002-scan.pdf", ".gitkeep", ".DS_Store", "Thumbs.db"):
            (root / src / name).write_bytes(b"x")
        _page(root, f"{src}/2026", "SRC-003-deep", "source")
        _page(root, src, "SRC-004-constraint", "constraint")
        page = root / src / "SRC-004-constraint.md"
        page.write_text(page.read_text(encoding="utf-8").replace("id: SRC-004", "id: CON-004"), encoding="utf-8")
    r = _lint_copy(setup)
    assert "Traceback" not in r.stderr, r.stderr
    out = r.stdout
    for name in ("notes.txt", "offer.pdf", "SRC-002-scan.pdf"):
        assert f"{src}/{name}: no source record" in out, (name, out)
    assert f"{src}/SRC-004-constraint.md: type constraint, but this folder holds only source records" in out, out
    assert f"{src}/2026: a folder among the source records" in out, out
    for name in ("SRC-001-ok", ".gitkeep", ".DS_Store", "Thumbs.db"):
        assert name not in out, (name, out)


def test_the_text_rules_for_source_records():
    """A record follows the rules of a page, except that it may name pages and
    inbox files that are gone and repeat a measure without its number."""
    src = "sys42/spec/archive/sources"

    def setup(root):
        _page(root, "sys42/spec/wiki/constraints", "CON-001-x", "constraint")
        for name, body in (("SRC-001-markdown", "See [CON-001](../../wiki/constraints/CON-001-x.md).\n"),
                           ("SRC-002-link", "See [[FR-...]].\n"),
                           ("SRC-003-variable", "# {{title}}\n"),
                           ("SRC-004-twice", "---\nid: SRC-004\ntype: source\n---\n"),
                           ("SRC-006-reordered", "---\n# copy\n\ntitle: x\ntags:\n  - a\n\nid: SRC-006\n---\n"),
                           ("SRC-007-titled", "See [CON-001](../../wiki/constraints/CON-001-x.md \"The limit\").\n"),
                           ("SRC-008-ok-rule", "---\nA paragraph between two rules.\n\n---\nid: a word\n"),
                           ("SRC-009-ok-long", "---\n" + "\n" * 300 + "- a: b\n" * 300 + "Text.\n"),
                           ("SRC-005-ok", "See [[FR-999-gone]], `inbox/gone.md` and [[CON-001-x]].\n"
                                          "The export takes under X minutes. `[[FR-...]]`\n")):
            _page(root, src, name, "source")
            with (root / src / f"{name}.md").open("a", encoding="utf-8") as f:
                f.write("\n" + body)
    r = _lint_copy(setup, dangling=True)
    assert "Traceback" not in r.stderr, r.stderr
    out = r.stdout
    for expected in ("SRC-001-markdown.md: Markdown link to ../../wiki/constraints/CON-001-x.md",
                     "SRC-002-link.md: template placeholder link [[FR-...]]",
                     "SRC-003-variable.md: template variable left on the page",
                     "SRC-004-twice.md: the frontmatter stands on the page twice",
                     "SRC-006-reordered.md: the frontmatter stands on the page twice",
                     "SRC-007-titled.md: Markdown link to ../../wiki/constraints/CON-001-x.md;"):
        assert expected in out, (expected, out)
    assert "SRC-005-ok" not in out and "SRC-008-ok" not in out and "SRC-009-ok" not in out, out


def test_any_in_a_pairing_allows_every_type():
    # `related` connects any type to any type, `sources` any type to a source,
    # `captured-pages` a source to any type.
    def setup(root):
        _page(root, "sys42/spec/wiki/stakeholders", "STK-001-x", "stakeholder")
        _page(root, "sys42/spec/archive/sources", "SRC-001-x", "source", 'captured-pages: ["[[STK-001-x]]"]\n')
        _fr(root, "FR-001-ok", _STORY + 'sources: ["[[SRC-001-x]]"]\nrelated: ["[[STK-001-x]]", "[[SRC-001-x]]"]\n')
        _fr(root, "FR-002-source-wrong", _STORY + 'sources: ["[[STK-001-x]]"]\n')
    r = _lint_copy(setup)
    assert "Traceback" not in r.stderr, r.stderr
    out = r.stdout
    assert "FR-002-source-wrong.md: sources links STK-001-x (stakeholder); relation sources allows source" in out, out
    assert "FR-001-ok" not in out, out
    assert "SRC-001-x.md" not in out, out


def test_a_broken_link_and_a_plain_value_are_no_target_findings():
    # A link to no page is lint_citations' finding, not this check's.
    # `raised-by: agent` is no link at all.
    def setup(root):
        _page(root, "sys42/spec/wiki/goals", "GOAL-001-x", "goal", "stereotype: vision\n")
        _page(root, "sys42/spec/wiki/issues", "ISS-001-x", "issue", 'raised-by: agent\nowner: "[[GOAL-001-x]]"\n')
        _fr(root, "FR-001-broken-link", _STORY + 'goal: ["[[GOAL-999-gone]]"]\n')
    r = _lint_copy(setup, dangling=True)
    assert "Traceback" not in r.stderr, r.stderr
    out = r.stdout
    assert "ISS-001-x.md: owner links GOAL-001-x (goal); relation owner allows stakeholder" in out, out
    assert "raised-by links" not in out, out
    assert "FR-001-broken-link.md: goal links" not in out, out
    assert "FR-001-broken-link.md: link [[GOAL-999-gone]] resolves to no file" in out, out


def test_a_page_cites_only_stable_targets():
    # systems42#214: atrium's Issues linked research in the inbox, by file
    # name and by path; the human moved one file and deleted the other.
    iss = "sys42/spec/wiki/issues"
    bodies = {
        "ISS-001-gone": "Research: [[astro-i18n-summary]] and [[ISS-999-gone|an Issue]].\n",
        "ISS-002-inbox-link": "See [[draft]] and [[spec/inbox/draft.md|the draft]].\n",
        "ISS-003-inbox-path": "See `raw/core-task-proposals.md`, [a draft](../../inbox/draft.md) and\n"
                              "`sys42/spec/inbox/my own notes.md`.\n",
        "ISS-004-wrong-folder": "See [[wiki/goals/ISS-001-gone]].\n",
        "ISS-005-ok": "See [[ISS-001-gone#Context|one]], [[#Below]], [[iss-001-GONE]], ![[logo.png]],\n"
                      "[[sys42/spec/wiki/issues/ISS-001-gone]], [[SRC-001-x]], [[Gr\u00f6\u00dfe]], [[SMART]] and [[both]].\n\n"
                      "| a |\n|---|\n| [[ISS-001-gone\\|one]] |\n\n"
                      "The inbox is `sys42/spec/inbox/`, once `raw/`; the archive `raw/captured/x.md`. `[[gone]]`\n"
                      "https://github.com/o/r/blob/0123abc/sys42/spec/inbox/draft.md\n\n"
                      "```\n[[gone]] raw/gone.md\n```\n",
    }

    def setup(root):
        for name, body in bodies.items():
            _page(root, iss, name, "issue")
            with (root / iss / f"{name}.md").open("a", encoding="utf-8") as f:
                f.write("\n" + body)
        _page(root, "sys42/spec/archive/sources", "SRC-001-x", "source")
        spec = root / "sys42" / "spec"
        (spec / "inbox").mkdir()
        # macOS may hand out the decomposed form of an umlaut
        for rel in ("inbox/draft.md", "inbox/both.md", "archive/both.md", "archive/logo.png", "wiki/Gro\u0308\u00dfe.md"):
            (spec / rel).write_text("x\n", encoding="utf-8")
        (spec / "index.md").write_text("- [[ISS-998-gone]]\n", encoding="utf-8")
    r = _lint_copy(setup, dangling=True)
    assert "Traceback" not in r.stderr, r.stderr
    out = r.stdout
    for expected in ("ISS-001-gone.md: link [[astro-i18n-summary]] resolves to no file",
                     "ISS-001-gone.md: link [[ISS-999-gone]] resolves to no file",
                     "ISS-002-inbox-link.md: cites inbox file draft;",
                     "ISS-002-inbox-link.md: cites inbox file spec/inbox/draft.md;",
                     "ISS-003-inbox-path.md: cites inbox file raw/core-task-proposals.md;",
                     "ISS-003-inbox-path.md: cites inbox file ../../inbox/draft.md;",
                     "ISS-003-inbox-path.md: cites inbox file sys42/spec/inbox/my own notes.md;",
                     "ISS-004-wrong-folder.md: link [[wiki/goals/ISS-001-gone]] resolves to no file",
                     "sys42/spec/index.md: link [[ISS-998-gone]] resolves to no file"):
        assert expected in out, (expected, out)
    assert "ISS-005-ok" not in out, out


def test_a_structured_list_is_checked_at_from_and_to():
    def setup(root):
        _page(root, "sys42/spec/wiki/goals", "GOAL-001-x", "goal", "stereotype: vision\n")
        _page(root, "sys42/spec/wiki/stakeholders", "STK-001-x", "stakeholder")
        _page(root, "sys42/spec/wiki/building-blocks", "BB-001-x", "building-block")
        _page(root, "sys42/spec/wiki/runtime-scenarios", "RS-001-steps", "runtime-scenario",
              'steps:\n'
              '  - {from: "[[STK-001-x]]", to: "[[BB-001-x]]", message: "[[GOAL-001-x]]"}\n'
              '  - {from: "[[BB-001-x]]", to: "[[GOAL-001-x]]", message: answers}\n')
        _page(root, "sys42/spec/wiki/deployment-nodes", "DN-001-connects", "deployment-node",
              'connects:\n  - {to: "[[BB-001-x]]", protocol: https}\n')
    r = _lint_copy(setup)
    assert "Traceback" not in r.stderr, r.stderr
    out = r.stdout
    assert ("RS-001-steps.md: steps links GOAL-001-x (goal); relation steps allows "
            "building-block, external-interface, deployment-node, stakeholder") in out, out
    # the stakeholder and the block are allowed, and a link in `message` is prose
    assert out.count("RS-001-steps.md: steps links") == 1, out
    assert ("DN-001-connects.md: connects links BB-001-x (building-block); relation connects allows "
            "deployment-node, external-interface") in out, out


def test_a_stereotypes_link_field_is_checked():
    def setup(root):
        _page(root, "sys42/spec/wiki/goals", "GOAL-001-x", "goal", "stereotype: vision\n")
        _page(root, "sys42/spec/wiki/building-blocks", "BB-001-x", "building-block")
        _fr(root, "FR-001-actor-wrong", 'stereotype: use-case\nlevel: sea\n'
                                        'primary-actor: "[[GOAL-001-x]]"\nuse-case-scope: "[[BB-001-x]]"\n')
    r = _lint_copy(setup)
    assert "Traceback" not in r.stderr, r.stderr
    out = r.stdout
    assert ("FR-001-actor-wrong.md: primary-actor links GOAL-001-x (goal); "
            "relation primary-actor allows stakeholder, external-interface, building-block") in out, out
    assert "use-case-scope links" not in out, out


def test_domain_term_links_stay_with_the_stricter_domain_term_check():
    # One defect, one finding: the domain-term check already demands a sum
    # type in `parent` and a structured domain term in `relationships`.
    def setup(root):
        _page(root, "sys42/spec/wiki/stakeholders", "STK-001-x", "stakeholder")
        _page(root, "sys42/spec/wiki/domain-terms", "DT-001-x", "domain-term",
              'stereotype: entity\nparent: ["[[STK-001-x]]"]\n'
              'relationships: [{to: "[[STK-001-x]]", kind: association}]\n')
    r = _lint_copy(setup)
    assert "Traceback" not in r.stderr, r.stderr
    out = r.stdout
    assert "DT-001-x.md: parent must resolve to another domain term with stereotype sum-type" in out, out
    assert "DT-001-x.md: relationship target must resolve to a structured domain term" in out, out
    assert "DT-001-x.md: parent links" not in out, out
    assert "DT-001-x.md: relationships links" not in out, out


def test_a_relation_without_an_edge_from_the_type_is_one_finding():
    # The metamodel finding says it once. The links on the pages do not repeat it.
    def setup(root):
        rel = root / "sys42" / "method" / "metamodel" / "relations" / "relation.goal.md"
        rel.write_text(rel.read_text(encoding="utf-8").replace(
            "from: functional-requirement", "from: quality-requirement"), encoding="utf-8")
        _page(root, "sys42/spec/wiki/stakeholders", "STK-001-x", "stakeholder")
        _fr(root, "FR-001-x", _STORY + 'goal: ["[[STK-001-x]]"]\n')
    r = _lint_copy(setup)
    assert "Traceback" not in r.stderr, r.stderr
    out = r.stdout
    assert "relation goal has no edge from functional-requirement" in out, out
    assert "goal links" not in out, out


def test_no_targets_skips_the_target_check():
    # for a project that syncs first and repairs its links in a second step
    def setup(root):
        _page(root, "sys42/spec/wiki/stakeholders", "STK-001-x", "stakeholder")
        _fr(root, "FR-001-goal-wrong", _STORY + 'goal: ["[[STK-001-x]]"]\n')
    assert "FR-001-goal-wrong.md: goal links STK-001-x" in _lint_copy(setup).stdout
    r = _lint_copy(setup, "--no-targets")
    assert "Traceback" not in r.stderr, r.stderr
    assert "goal links" not in r.stdout, r.stdout
    assert "metamodel-lint:" in r.stdout, r.stdout


def test_a_use_case_sits_below_each_use_case_parent():
    """FR-019: kite, sea, fish; skipping a level and mixing stereotypes are allowed."""
    uc = ("stereotype: use-case\nprimary-actor: \"[[STK-001-x]]\"\n"
          "use-case-scope: \"[[BB-001-x]]\"\n")
    def setup(root):
        _fr(root, "FR-001-kite", uc + "level: kite\n")
        _fr(root, "FR-002-kite-under-kite", uc + "level: kite\nparent: [\"[[FR-001-kite]]\"]\n")
        _fr(root, "FR-003-fish-under-kite", uc + "level: fish\nparent: [\"[[FR-001-kite]]\"]\n")
        _fr(root, "FR-004-sea-under-fish", uc + "level: sea\nparent: [\"[[FR-003-fish-under-kite]]\"]\n")
        _fr(root, "FR-005-epic-under-kite", "stereotype: agile\nlevel: epic\nparent: [\"[[FR-001-kite]]\"]\n")
    r = _lint_copy(setup)
    assert "Traceback" not in r.stderr, r.stderr
    out = r.stdout
    assert "FR-002-kite-under-kite.md: use case at kite must sit below its use-case parent FR-001-kite at kite" in out, out
    assert "FR-004-sea-under-fish.md: use case at sea must sit below its use-case parent FR-003-fish-under-kite at fish" in out, out
    assert "FR-003-fish-under-kite.md: use case" not in out, out
    assert "FR-005-epic-under-kite" not in out, out


def _use_case(actors: str, scope: str = "BB-001-shop") -> str:
    return f'stereotype: use-case\nlevel: sea\n{actors}use-case-scope: "[[{scope}]]"\n'


def test_actor_fields_take_three_types():
    def setup(root):
        _page(root, "sys42/spec/wiki/stakeholders", "STK-001-x", "stakeholder")
        _page(root, "sys42/spec/wiki/external-interfaces", "EIF-001-x", "external-interface")
        _page(root, "sys42/spec/wiki/building-blocks", "BB-001-shop", "building-block")
        _page(root, "sys42/spec/wiki/building-blocks", "BB-002-other", "building-block")
        _page(root, "sys42/spec/wiki/goals", "GOAL-001-x", "goal", "stereotype: vision\n")
        for n, actor in enumerate(("STK-001-x", "EIF-001-x", "BB-002-other"), 1):
            _fr(root, f"FR-00{n}-ok", _use_case(f'primary-actor: "[[{actor}]]"\n'))
        _fr(root, "FR-004-ok", _use_case('primary-actor: "[[STK-001-x]]"\nsupporting-actors:\n'
                                         '  - "[[EIF-001-x]]"\n  - "[[BB-002-other|the other]]"\n'))
        _fr(root, "FR-005-ok", _use_case('primary-actor: "[[STK-001-x]]"\nsupporting-actors: []\n'))
        _fr(root, "FR-006-wrong", _use_case('primary-actor: "[[STK-001-x]]"\n'
                                            'supporting-actors: ["[[GOAL-001-x]]"]\n'))
    r = _lint_copy(setup)
    assert "Traceback" not in r.stderr, r.stderr
    out = r.stdout
    assert "-ok.md" not in out, out
    assert ("FR-006-wrong.md: supporting-actors links GOAL-001-x (goal); relation supporting-actors "
            "allows stakeholder, external-interface, building-block") in out, out


def test_a_use_case_has_one_primary_actor_and_one_scope():
    def setup(root):
        actor = 'primary-actor: "[[STK-001-x]]"\n'
        _fr(root, "FR-001-two-actors", _use_case('primary-actor: ["[[STK-001-x]]", "[[STK-002-y]]"]\n'))
        _fr(root, "FR-002-text-actor", _use_case("primary-actor: the customer\n"))
        _fr(root, "FR-003-two-scopes", f'stereotype: use-case\nlevel: sea\n{actor}'
                                       'use-case-scope: ["[[BB-001-x]]", "[[CTX-001-x]]"]\n')
        _fr(root, "FR-004-no-list", _use_case(actor + 'supporting-actors: "[[STK-002-y]]"\n'))
        _fr(root, "FR-005-text-in-list", _use_case(actor + "supporting-actors: [the bank]\n"))
        _fr(root, "FR-006-unquoted", _use_case("primary-actor: [[STK-001-x]]\n"))
        for n, value in enumerate(("false", "0"), 8):
            _fr(root, f"FR-00{n}-no-link", _use_case(f"primary-actor: {value}\n"))
        _fr(root, "FR-010-false-scope", f'stereotype: use-case\nlevel: sea\n{actor}use-case-scope: false\n')
        for n, value in enumerate(("false", "{}"), 11):
            _fr(root, f"FR-0{n}-no-list", _use_case(actor + f"supporting-actors: {value}\n"))
        _fr(root, "FR-007-old-field", f'stereotype: use-case\nlevel: sea\n{actor}'
                                      'scope-building-block: "[[BB-001-x]]"\n')
    r = _lint_copy(setup)
    assert "Traceback" not in r.stderr, r.stderr
    out = r.stdout
    for name in ("FR-001-two-actors", "FR-002-text-actor", "FR-006-unquoted", "FR-008-no-link", "FR-009-no-link"):
        assert f"{name}.md: primary-actor must hold exactly one wikilink" in out, out
    for name in ("FR-003-two-scopes", "FR-010-false-scope"):
        assert f"{name}.md: use-case-scope must hold exactly one wikilink" in out, out
    for name in ("FR-004-no-list", "FR-005-text-in-list", "FR-011-no-list", "FR-012-no-list"):
        assert f"{name}.md: supporting-actors must be a list of wikilinks" in out, out
    assert "FR-007-old-field.md: field scope-building-block is not declared" in out, out
    assert "FR-007-old-field.md: required field use-case-scope is missing" in out, out


def test_a_building_block_names_no_requirement_or_goal_in_drivers():
    """DR-057: the requirement names the block in implemented-by:; other types keep their drivers:."""
    def setup(root):
        wiki = "sys42/spec/wiki/"
        _fr(root, "FR-001-pay", "stereotype: agile\nlevel: story\nimplemented-by: [\"[[BB-001-shop]]\"]\n")
        _page(root, wiki + "goals", "GOAL-001-sell", "goal")
        _page(root, wiki + "quality-requirements", "QR-001-fast", "quality-requirement")
        _page(root, wiki + "constraints", "CON-001-law", "constraint")
        drivers = 'drivers: ["[[FR-001-pay]]", "[[GOAL-001-sell]]", "[[QR-001-fast]]", "[[CON-001-law]]"]\n'
        _page(root, wiki + "building-blocks", "BB-001-shop", "building-block", drivers)
        _page(root, wiki + "decisions", "DR-001-x", "decision", drivers)
    r = _lint_copy(setup)
    assert "Traceback" not in r.stderr, r.stderr
    found = sorted(re.findall(r"(\S+)\.md: drivers links (\S+)", r.stdout))
    assert [(Path(p).name, stem) for p, stem in found] == [
        ("BB-001-shop", "FR-001-pay"), ("BB-001-shop", "GOAL-001-sell")], r.stdout


def test_an_actor_linked_in_a_step_is_in_a_field():
    def setup(root):
        for stem in ("STK-001-reader", "STK-002-seller"):
            _page(root, "sys42/spec/wiki/stakeholders", stem, "stakeholder")
        for stem in ("EIF-001-bank", "EIF-002-wholesaler"):
            _page(root, "sys42/spec/wiki/external-interfaces", stem, "external-interface")
        blocks = "sys42/spec/wiki/building-blocks"
        _page(root, "sys42/spec/wiki/context", "CTX-001-x", "context")
        _page(root, blocks, "BB-001-shop", "building-block", 'parent: "[[CTX-001-x]]"\n')
        _page(root, blocks, "BB-002-cart", "building-block", 'parent: "[[BB-001-shop]]"\n')
        _page(root, blocks, "BB-003-stock", "building-block", 'parent: "[[CTX-001-x]]"\n')

        def use_case(stem, body, more="supporting-actors: []\n", scope="BB-001-shop"):
            _fr(root, stem, _use_case('primary-actor: "[[STK-001-reader]]"\n' + more, scope))
            page = root / f"sys42/spec/wiki/functional-requirements/{stem}.md"
            page.write_text(page.read_text(encoding="utf-8") + "\n" + body, encoding="utf-8")

        use_case("FR-001-step", "## Main flow\n\n1. [[STK-001-reader]] pays.\n2. [[EIF-001-bank|The bank]] confirms.\n")
        use_case("FR-002-extension", "## Erweiterungen\n\n- *1a.* Out of stock \u2192 ask [[EIF-002-wholesaler]].\n"
                                     "- **1b.** Unclear \u2192 [[STK-002-seller]] calls.\n")
        use_case("FR-003-wrapped", "1. The shop sends the order\n   to [[EIF-001-bank]].\n"
                                   "2. The shop waits\nfor [[EIF-002-wholesaler]].\n")
        use_case("FR-004-nested", "- *1a.* No stock.\n  1. [[STK-002-seller]] orders it.\n\n     Later [[EIF-001-bank]] pays.\n")
        use_case("FR-005-path", "1. [[wiki/external-interfaces/EIF-001-bank#Flows|Bank]] pays.\n")
        use_case("FR-006-no-field", "1. [[EIF-001-bank]] pays.\n", more="")
        # a building block is an actor when it stands outside the block that is the scope
        use_case("FR-007-other-block", "1. The shop asks [[BB-003-stock]].\n")
        use_case("FR-008-blocks-ok", "1. The shop asks [[BB-003-stock]], [[BB-002-cart]] and [[BB-001-shop]].\n",
                 more='supporting-actors: ["[[BB-003-stock]]"]\n')
        use_case("FR-009-whole-system-ok", "1. [[BB-001-shop]] asks [[BB-003-stock]].\n", scope="CTX-001-x")
        use_case("FR-014-no-scope-page", "1. [[BB-001-shop]] asks [[BB-003-stock]].\n", scope="BB-099-gone")
        use_case("FR-010-named-ok", "1. [[EIF-001-bank]] pays, [[STK-002-seller]] packs in [[BB-001-shop]].\n",
                 more='supporting-actors: ["[[EIF-001-bank]]", "[[STK-002-seller]]"]\n')
        # an interest, a list that is no step, a code span and text after the steps
        use_case("FR-011-elsewhere-ok", "## Stakeholders & interests\n\n- [[STK-002-seller]] \u2014 fewer calls.\n"
                                        "- 2nd reader: [[STK-002-seller]].\n\n"
                                        "1. The reader pays, `[[EIF-001-bank]]` stays literal.\n\n"
                                        "[[EIF-002-wholesaler]] is described elsewhere.\n\n"
                                        "- *1a.* Fails.\n- [[EIF-001-bank]] is no step.\n"
                                        "> [!note] Open points\n> [[STK-002-seller]] decides.\n")
        use_case("FR-012-deprecated-ok", "1. [[EIF-001-bank]] pays.\n", more="status: deprecated\n")
        _fr(root, "FR-013-story-ok", "stereotype: agile\nlevel: story\n")
        page = root / "sys42/spec/wiki/functional-requirements/FR-013-story-ok.md"
        page.write_text(page.read_text(encoding="utf-8") + "\n1. [[EIF-001-bank]] pays.\n", encoding="utf-8")
    r = _lint_copy(setup)
    assert "Traceback" not in r.stderr, r.stderr
    out = r.stdout
    found = sorted(re.findall(r"(FR-\d+)-\S+\.md: a step links (\S+),", out))
    assert found == [("FR-001", "EIF-001-bank"), ("FR-002", "EIF-002-wholesaler"), ("FR-002", "STK-002-seller"),
                     ("FR-003", "EIF-001-bank"), ("FR-003", "EIF-002-wholesaler"),
                     ("FR-004", "EIF-001-bank"), ("FR-004", "STK-002-seller"),
                     ("FR-005", "EIF-001-bank"), ("FR-006", "EIF-001-bank"),
                     ("FR-007", "BB-003-stock")], out
    assert "supporting-actors (an external system is an actor too)" in out, out
    assert "supporting-actors (a building block outside the scope is an actor too)" in out, out
    assert "-ok.md" not in out, out


def test_a_building_block_actor_stands_outside_the_scope():
    def setup(root):
        folder = "sys42/spec/wiki/building-blocks"
        _page(root, "sys42/spec/wiki/context", "CTX-001-x", "context")
        _page(root, "sys42/spec/wiki/stakeholders", "STK-001-x", "stakeholder")
        _page(root, folder, "BB-001-shop", "building-block", 'parent: "[[CTX-001-x]]"\n')
        _page(root, folder, "BB-002-cart", "building-block", 'parent: "[[BB-001-shop]]"\n')
        _page(root, folder, "BB-003-price", "building-block", 'parent: "[[BB-002-cart]]"\n')
        _page(root, folder, "BB-004-stock", "building-block")
        # a cycle in parent: is another check's concern, but must not hang this one
        _page(root, folder, "BB-005-a", "building-block", 'parent: "[[BB-006-b]]"\n')
        _page(root, folder, "BB-006-b", "building-block", 'parent: "[[BB-005-a]]"\n')
        actor = 'primary-actor: "[[{}]]"\n'.format
        _fr(root, "FR-001-same", _use_case(actor("BB-002-cart"), "BB-002-cart"))
        _fr(root, "FR-002-inside", _use_case(actor("STK-001-x") + 'supporting-actors: ["[[BB-003-price]]"]\n'))
        _fr(root, "FR-003-containing", _use_case(actor("BB-001-shop"), "BB-003-price"))
        _fr(root, "FR-004-neighbour-ok", _use_case(actor("BB-004-stock"), "BB-002-cart"))
        _fr(root, "FR-005-whole-system", _use_case(actor("BB-004-stock"), "CTX-001-x"))
        _fr(root, "FR-006-cycle-ok", _use_case(actor("BB-005-a"), "BB-004-stock"))
        # the scope of a kite is guidance, never a finding
        _fr(root, "FR-007-kite-on-block-ok",
            _use_case(actor("STK-001-x")).replace("level: sea", "level: kite"))
    r = _lint_copy(setup)
    assert "Traceback" not in r.stderr, r.stderr
    out = r.stdout
    assert "FR-001-same.md: actor BB-002-cart is the scope" in out, out
    assert "FR-002-inside.md: actor BB-003-price lies inside the scope" in out, out
    assert "FR-003-containing.md: actor BB-001-shop contains the scope" in out, out
    assert "FR-005-whole-system.md: actor BB-004-stock lies inside the whole system" in out, out
    assert "-ok.md" not in out, out


def test_stories_under_an_epic_under_a_use_case_count():
    """FR-019 allows an epic under a use case; its stories count towards the use case."""
    ok = "delivery-checked: 2026-10-28T10:00:00+01:00\n"
    uc = ("stereotype: use-case\nlevel: sea\nprimary-actor: \"[[STK-001-x]]\"\n"
          "use-case-scope: \"[[BB-001-x]]\"\n")
    def setup(root):
        _fr(root, "FR-001-uc", uc + "delivery: implemented\n" + ok)
        _fr(root, "FR-002-epic", "stereotype: agile\nlevel: epic\nparent: [\"[[FR-001-uc]]\"]\n")
        _fr(root, "FR-003-feature", "stereotype: agile\nlevel: feature\nparent: [\"[[FR-002-epic]]\"]\n")
        _fr(root, "FR-004-story", "stereotype: agile\nlevel: story\nparent: [\"[[FR-003-feature]]\"]\n"
                                 "delivery: implemented\n" + ok)
        _fr(root, "FR-005-uc-open", uc + "delivery: implemented\n" + ok)
        _fr(root, "FR-006-epic-open", "stereotype: agile\nlevel: epic\nparent: [\"[[FR-005-uc-open]]\"]\n")
        _fr(root, "FR-007-story-open", "stereotype: agile\nlevel: story\nparent: [\"[[FR-006-epic-open]]\"]\n")
    r = _lint_copy(setup)
    assert "Traceback" not in r.stderr, r.stderr
    out = r.stdout
    assert "FR-001-uc.md" not in out, out
    assert "FR-005-uc-open.md: delivery implemented, but refining story FR-007-story-open is without delivery" in out, out


def test_reminds_of_the_final_check_until_the_capture_is_committed():
    def setup(commit):
        def run(root):
            git = ["git", "-c", "user.name=t", "-c", "user.email=t@example.org"]
            _roadmap_fixtures(root)
            subprocess.run([*git, "init", "-q"], cwd=root, check=True)
            _page(root, "sys42/spec/archive/sources", "SRC-001-interview", "source",
                  "origin: a conversation\nsha256: n/a\n")
            if commit:
                subprocess.run([*git, "add", "-A"], cwd=root, check=True)
                subprocess.run([*git, "commit", "-qm", "x"], cwd=root, check=True)
        return run
    reminder = "do the final check of the sys42-capture skill now"
    pending, done = _lint_copy(setup(False)), _lint_copy(setup(True))
    assert pending.returncode == 0 and reminder in pending.stdout, pending.stdout + pending.stderr
    assert done.returncode == 0 and reminder not in done.stdout, done.stdout + done.stderr


def test_a_new_project_without_a_source_gets_no_reminder():
    def setup(root):
        _roadmap_fixtures(root)
        subprocess.run(["git", "init", "-q"], cwd=root, check=True)
        (root / "sys42/spec/archive/sources/.gitkeep").touch()
    r = _lint_copy(setup)
    assert r.returncode == 0 and "final check" not in r.stdout, r.stdout + r.stderr


_HEAD = "status: draft\ncreated: 2026-01-01\nupdated: 2026-01-02\n"
_WIKI = "sys42/spec/wiki"


def test_every_page_fills_the_universal_fields():
    def setup(root):
        _page(root, f"{_WIKI}/stakeholders", "STK-001-ok", "stakeholder", _HEAD)
        _page(root, f"{_WIKI}/stakeholders", "STK-002-bare", "stakeholder", "status:\ncreated: 2026-01-01\n")
        (root / _WIKI / "stakeholders" / "STK-003-no-title.md").write_text(
            f"---\nid: STK-003\ntype: stakeholder\n{_HEAD}---\n", encoding="utf-8")
        (root / _WIKI / "stakeholders" / "STK-004-no-type.md").write_text(
            f"---\nid: STK-004\ntitle: x\n{_HEAD}---\n", encoding="utf-8")
        _page(root, f"{_WIKI}/stakeholders", "STK-005-odd", "person", _HEAD)
    out = _lint_copy(setup, fill=False).stdout
    assert "STK-001-ok" not in out, out
    assert "STK-002-bare.md: field status is missing or empty" in out, out
    assert "STK-002-bare.md: field updated is missing or empty" in out, out
    assert "STK-002-bare.md: field created" not in out, out
    assert "STK-003-no-title.md: field title is missing or empty" in out, out
    assert "STK-004-no-type.md: field type is missing or empty" in out, out
    assert "STK-005-odd.md: unknown type person" in out, out


def test_a_goal_fills_the_required_fields_of_its_stereotype():
    def setup(root):
        page = root / "sys42/method/metamodel/stereotypes/stereotype.goal.objective.md"
        text = page.read_text(encoding="utf-8")
        assert "\nfields:\n" in text, text
        page.write_text(text.replace("\nfields:\n", "\nfields:\n  - {name: sponsor, kind: scalar, required: true}\n", 1), encoding="utf-8")
        _page(root, f"{_WIKI}/goals", "GOAL-001-ok", "goal", "stereotype: objective\nsponsor: x\n")
        _page(root, f"{_WIKI}/goals", "GOAL-002-blank", "goal", 'stereotype: objective\nsponsor: "  "\n')
        _page(root, f"{_WIKI}/goals", "GOAL-003-no-stereotype", "goal", "")
    out = _lint_copy(setup).stdout
    assert "GOAL-001-ok" not in out, out
    assert "GOAL-002-blank.md: required field sponsor is missing or empty" in out, out
    assert out.count("GOAL-003-no-stereotype.md: ") == 1, out


def test_every_type_reports_an_undeclared_field():
    """Each type once, so that a new type cannot slip through."""
    import yaml
    specs = [yaml.safe_load(p.read_text(encoding="utf-8").split("---\n")[1])
             for p in sorted((REPO / "sys42/method/metamodel/types").glob("type.*.md"))]
    assert len(specs) > 15, len(specs)
    extra = {"functional-requirement": "stereotype: agile\nlevel: story\n", "goal": "stereotype: vision\n"}

    def setup(root):
        for spec in specs:
            _page(root, f"sys42/spec/{spec['folder']}", f"{spec['prefix']}-001-x", spec["name"],
                  extra.get(spec["name"], "") + "invented: 1\n")
    out = _lint_copy(setup).stdout
    for spec in specs:
        found = [line for line in out.splitlines()
                 if f"{spec['prefix']}-001-x.md: field invented is not declared by {spec['name']}" in line]
        assert len(found) == 1, f"{spec['name']}: {found}\n{out}"


def test_the_status_is_one_of_the_types_lifecycle():
    def setup(root):
        for name, type_name, folder, status in (
                ("STK-001-ok", "stakeholder", f"{_WIKI}/stakeholders", "deprecated"),
                ("STK-002-invented", "stakeholder", f"{_WIKI}/stakeholders", "done"),
                ("STK-003-of-an-issue", "stakeholder", f"{_WIKI}/stakeholders", "open"),
                ("ISS-001-ok", "issue", f"{_WIKI}/issues", "in-progress"),
                ("ISS-002-of-a-page", "issue", f"{_WIKI}/issues", "accepted"),
                ("SRC-001-of-a-page", "source", "sys42/spec/archive/sources", "draft")):
            _page(root, folder, name, type_name, f"status: {status}\n")
        _fr(root, "FR-001-invented", "stereotype: agile\nlevel: story\nstatus: done\n")
    out = _lint_copy(setup).stdout
    assert "STK-001-ok" not in out and "ISS-001-ok" not in out, out
    content, issue = "draft, review, accepted, deprecated", "open, in-progress, resolved, wontfix"
    assert f"STK-002-invented.md: status done is not one of {content}" in out, out
    assert f"STK-003-of-an-issue.md: status open is not one of {content}" in out, out
    assert f"ISS-002-of-a-page.md: status accepted is not one of {issue}" in out, out
    assert "SRC-001-of-a-page.md: status draft is not one of captured" in out, out
    assert f"FR-001-invented.md: status done is not one of {content}" in out, out


def test_dates_are_valid():
    def setup(root):
        def decision(name, extra):
            _page(root, f"{_WIKI}/decisions", name, "decision-record", extra)
        decision("DR-001-ok", 'created: 2026-01-01\nupdated: "2026-01-02"\ndecided:\n')
        decision("DR-002-word", "updated: yesterday\n")
        decision("DR-003-german", "decided: 31.12.2026\n")
        decision("DR-004-time", "created: 2026-01-01 10:00:00\n")
        decision("DR-006-month-ok", "decided: 2026-12\n")
        decision("DR-007-no-such-month", "decided: 2026-13\n")
        decision("DR-008-month-only", "updated: 2026-12\n")
        decision("DR-005-no-such-day", 'updated: "2026-02-30"\n')
    out = _lint_copy(setup).stdout
    assert "DR-001-ok" not in out, out
    assert "DR-006-month-ok" not in out, out
    assert "DR-007-no-such-month.md: decided 2026-13 is not a date" in out, out
    assert "DR-008-month-only.md: updated 2026-12 is not a date" in out, out
    assert "DR-002-word.md: updated yesterday is not a date" in out, out
    assert "DR-003-german.md: decided 31.12.2026 is not a date" in out, out
    assert "DR-004-time.md: created 2026-01-01 10:00:00 is not a date" in out, out
    assert "DR-005-no-such-day.md: updated 2026-02-30 is not a date" in out, out


def test_an_issue_has_a_resolved_date_exactly_when_closed():
    def setup(root):
        for name, extra in (
                ("ISS-001-open-ok", "status: open\nresolved:\n"),
                ("ISS-002-closed-ok", "status: resolved\nresolved: 2026-01-02\n"),
                ("ISS-003-resolved", "status: resolved\n"),
                ("ISS-004-wontfix", "status: wontfix\nresolved:\n"),
                ("ISS-005-in-progress", "status: in-progress\nresolved: 2026-01-02\n")):
            _page(root, f"{_WIKI}/issues", name, "issue", extra)
    out = _lint_copy(setup).stdout
    assert "-ok.md" not in out, out
    assert "ISS-003-resolved.md: status is resolved, but resolved: has no date" in out, out
    assert "ISS-004-wontfix.md: status is wontfix, but resolved: has no date" in out, out
    assert "ISS-005-in-progress.md: resolved: has a date, but status is in-progress" in out, out


def test_findings_name_the_page_with_the_rules():
    def setup(root):
        _fr(root, "FR-001-no-actor", "stereotype: use-case\nlevel: sea\nprimary-actor:\nuse-case-scope: \"[[BB-001-x]]\"\n")
        _fr(root, "FR-002-no-scope", "stereotype: use-case\nlevel: sea\nprimary-actor: \"[[STK-001-x]]\"\n")
        _fr(root, "FR-003-no-stereotype", "level: story\n")
        _fr(root, "FR-004-ok", "stereotype: agile\nlevel: story\n")
        _fr(root, "FR-005-broken", "stereotype: [\n")
    out = _lint_copy(setup).stdout
    assert "Before you fix these pages, read how to write them:" in out, out
    reads = [line for line in out.splitlines() if line.startswith("  read ")]
    folder = "  read sys42/method/metamodel/"
    assert reads == [folder + "stereotypes/stereotype.functional-requirement.use-case.md",
                     folder + "types/type.functional-requirement.md"], out


if __name__ == "__main__":
    # Every test of this file: a list kept by hand missed four of them.
    for name, test in list(globals().items()):
        if name.startswith("test_"):
            test()
    print("ALL PASSED")
