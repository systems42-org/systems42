"""`sys42/method/scripts/new-page.py` (DR-044): every type, stereotype and level
assembles into a page whose frontmatter parses and carries only the keys the
metamodel allows, with no template markers left. No pytest dependency.

Run from the repository root:
    python3 maintainer/tests/test_new_page.py
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[2]
SCRIPT = REPO / "sys42" / "method" / "scripts" / "new-page.py"
sys.path.insert(0, str(REPO / "sys42" / "method" / "scripts"))
import metamodel as mm  # noqa: E402


def new_page(*args, root: Path = REPO) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(SCRIPT), *args, "--root", str(root / "sys42")],
                          capture_output=True, text=True)


def _combinations(model: mm.Metamodel):
    for type_name in sorted(model.types):
        field = model.stereotype_field(type_name)
        stereotypes = model.stereotype_values(type_name) if field else []
        if not field or not field.get("required"):
            stereotypes = [""] + stereotypes
        for st in stereotypes:
            levels = [str(x) for x in (model.stereotypes.get((type_name, st)) or {}).get("levels") or []]
            for level in levels or [""]:
                yield type_name, st, level


def test_every_combination_assembles():
    model = mm.Metamodel(REPO / "sys42")
    seen = 0
    for type_name, st, level in _combinations(model):
        prefix = model.types[type_name]["prefix"]
        args = [type_name, "--title", "A page", "--id", f"{prefix}-999", "--stdout"]
        args += ["--stereotype", st] if st else []
        args += ["--level", level] if level else []
        r = new_page(*args)
        where = f"{type_name}/{st or '-'}/{level or '-'}"
        assert r.returncode == 0, f"{where}: {r.stderr}"
        fm, body = mm.split(r.stdout)
        assert fm, f"{where}: no frontmatter"
        data = yaml.safe_load(fm)
        assert data["id"] == f"{prefix}-999" and data["title"] == "A page", f"{where}: {data}"
        extra = set(data) - model.allowed_keys(type_name, st)
        assert not extra, f"{where}: keys outside the metamodel: {sorted(extra)}"
        if st:
            assert data.get("stereotype") == st, f"{where}: stereotype {data.get('stereotype')}"
        if level:
            assert str(data.get("level")) == level, f"{where}: level {data.get('level')}"
        for marker in ("<!-- super -->", "<!-- levels:", "{{id}}", "{{title}}", "{{date}}"):
            assert marker not in r.stdout, f"{where}: {marker} left on the page"
        seen += 1
    assert seen > 17, seen


def test_level_blocks_follow_the_level():
    def body(level):
        r = new_page("functional-requirement", "--title", "x", "--id", "FR-999", "--stdout",
                     "--stereotype", "agile", "--level", level)
        assert r.returncode == 0, r.stderr
        return r.stdout
    epic, story = body("epic"), body("story")
    assert epic != story
    assert "Acceptance criteria" in story and "Acceptance criteria" not in epic, story


def test_titles_round_trip_through_yaml():
    for title in ("Yes", "No", "123", "null", 'Ship: the "fast" way', "#1 rule", "  padded", "Plain title"):
        r = new_page("constraint", "--title", title, "--id", "CON-999", "--stdout")
        assert r.returncode == 0, r.stderr
        assert yaml.safe_load(mm.split(r.stdout)[0])["title"] == title, (title, r.stdout)
    r = new_page("constraint", "--title", "Plain title", "--id", "CON-999", "--stdout")
    assert "\ntitle: Plain title\n" in r.stdout, r.stdout


def test_an_explicit_id_is_checked():
    r = new_page("constraint", "--title", "x", "--id", "../../escape", "--stdout")
    assert r.returncode == 2 and "CON-NNN" in r.stderr, r.stderr
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        for rel in ("sys42/method/metamodel", "sys42/method/templates"):
            shutil.copytree(REPO / rel, root / rel)
        folder = root / "sys42" / "spec" / "wiki" / "constraints"
        folder.mkdir(parents=True)
        (folder / "CON-007-old-title.md").write_text("---\nid: CON-007\n---\n", encoding="utf-8")
        r = new_page("constraint", "--title", "New title", "--id", "CON-007", root=root)
        assert r.returncode == 1 and "CON-007-old-title.md" in r.stderr, r.stderr
        assert not (folder / "CON-007-new-title.md").exists()
        # a retired ID, deleted from the folder but known to Git, stays retired
        env = {"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@localhost",
               "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@localhost"}
        git = lambda *a: subprocess.run(["git", "-C", str(root), *a], check=True, capture_output=True,
                                        env={**__import__("os").environ, **env})
        git("init", "-q"); git("add", "-A"); git("commit", "-q", "-m", "c")
        git("rm", "-q", "sys42/spec/wiki/constraints/CON-007-old-title.md"); git("commit", "-q", "-m", "retire")
        r = new_page("constraint", "--title", "New title", "--id", "CON-007", root=root)
        assert r.returncode == 1 and "CON-007-old-title.md" in r.stderr, r.stderr
        r = new_page("constraint", "--title", "New title", "--id", "CON-070", root=root)
        assert r.returncode == 0 and (folder / "CON-070-new-title.md").is_file(), r.stderr


def test_a_project_default_applies_to_an_optional_stereotype():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        for rel in ("sys42/method/metamodel", "sys42/method/templates"):
            shutil.copytree(REPO / rel, root / rel)
        (root / "sys42" / "sys42.yaml").write_text(
            "default_stereotypes:\n  domain-term: entity\n", encoding="utf-8")
        r = new_page("domain-term", "--title", "Order", "--id", "DT-999", "--stdout", root=root)
        assert r.returncode == 0, r.stderr
        data = yaml.safe_load(mm.split(r.stdout)[0])
        assert data.get("stereotype") == "entity" and "attributes" in data, data
        r = new_page("domain-term", "--title", "Order", "--id", "DT-999", "--stdout")
        assert not yaml.safe_load(mm.split(r.stdout)[0]).get("stereotype"), r.stdout


def test_a_template_the_language_lacks_falls_back_to_english():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        for rel in ("sys42/method/metamodel", "sys42/method/templates"):
            shutil.copytree(REPO / rel, root / rel)
        de = root / "sys42" / "method" / "templates" / "de"
        de.mkdir()
        shutil.copy(REPO / "sys42/method/templates/en/template.functional-requirement.md", de)
        (root / "sys42" / "sys42.yaml").write_text("language: de\n", encoding="utf-8")
        r = new_page("functional-requirement", "--title", "x", "--id", "FR-999", "--stdout",
                     "--stereotype", "agile", "--level", "story", root=root)
        assert r.returncode == 0, r.stderr
        assert "Acceptance criteria" in r.stdout, r.stdout


def _fr_tree(root: Path, pages: dict[str, tuple[str, str]]) -> None:
    """A schema copy plus FR pages `{stem: (stereotype, level)}`."""
    for rel in ("sys42/method/metamodel", "sys42/method/templates"):
        shutil.copytree(REPO / rel, root / rel)
    folder = root / "sys42" / "spec" / "wiki" / "functional-requirements"
    folder.mkdir(parents=True)
    for stem, (stereotype, level) in pages.items():
        (folder / f"{stem}.md").write_text(
            f"---\nid: {stem[:6]}\ntype: functional-requirement\ntitle: x\n"
            f"stereotype: {stereotype}\nlevel: {level}\n---\n", encoding="utf-8")


def _child(root: Path, *args: str) -> tuple[subprocess.CompletedProcess, dict]:
    r = new_page("functional-requirement", "--title", "Child", "--id", "FR-900", "--stdout",
                 *args, root=root)
    return r, (yaml.safe_load(mm.split(r.stdout)[0]) if r.returncode == 0 else {})


def test_a_child_inherits_the_stereotype_and_the_next_level():
    """FR-019: kite -> sea -> fish, EARS -> EARS, no parent -> project default."""
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _fr_tree(root, {"FR-001-kite": ("use-case", "kite"), "FR-002-sea": ("use-case", "sea"),
                        "FR-003-reporting": ("ears", "feature")})
        r, d = _child(root, "--parent", "FR-001")
        assert r.returncode == 0, r.stderr
        assert (d["stereotype"], d["level"], d["parent"]) == ("use-case", "sea", ["[[FR-001-kite]]"]), d
        r, d = _child(root, "--parent", "[[FR-002-sea]]")
        assert (d.get("stereotype"), d.get("level")) == ("use-case", "fish"), r.stderr
        # the parent comes before the project default
        (root / "sys42" / "sys42.yaml").write_text(
            "default_stereotypes:\n  functional-requirement: prose\n", encoding="utf-8")
        r, d = _child(root, "--parent", "FR-003-reporting")
        assert (d.get("stereotype"), d.get("level")) == ("ears", "requirement"), r.stderr
        # several parents: the level below the deepest, whatever their order; all are stored
        r, d = _child(root, "--parent", "FR-002", "--parent", "FR-001")
        assert (d.get("stereotype"), d.get("level")) == ("use-case", "fish"), r.stderr
        assert d.get("parent") == ["[[FR-002-sea]]", "[[FR-001-kite]]"], d
        # no parent: the project default
        r, d = _child(root)
        assert (d.get("stereotype"), d.get("level"), d.get("parent")) == ("prose", "feature", []), r.stderr


def test_a_use_case_child_sits_below_its_parent_and_may_skip_a_level():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _fr_tree(root, {"FR-001-kite": ("use-case", "kite"), "FR-002-sea": ("use-case", "sea"),
                        "FR-003-fish": ("use-case", "fish")})
        r, d = _child(root, "--parent", "FR-001", "--level", "fish")
        assert (d.get("stereotype"), d.get("level")) == ("use-case", "fish"), r.stderr
        for parent, level in (("FR-001", "kite"), ("FR-002", "sea"), ("FR-002", "kite")):
            r, _ = _child(root, "--parent", parent, "--level", level)
            assert r.returncode == 2 and "must sit below each use-case parent" in r.stderr, (parent, level, r.stderr)
        r, _ = _child(root, "--parent", "FR-003")
        assert r.returncode == 2 and "lowest level of use-case" in r.stderr, r.stderr


def test_an_explicit_stereotype_wins_and_asks_for_the_level():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _fr_tree(root, {"FR-001-kite": ("use-case", "kite"), "FR-002-sea": ("use-case", "sea"),
                        "FR-003-epic": ("agile", "epic")})
        r, _ = _child(root, "--parent", "FR-002", "--stereotype", "agile")
        assert r.returncode == 2 and "choose the level with --level" in r.stderr, r.stderr
        r, d = _child(root, "--parent", "FR-002", "--stereotype", "agile", "--level", "story")
        assert (d.get("stereotype"), d.get("level")) == ("agile", "story"), r.stderr
        # mixing is allowed, even an epic under a kite
        r, d = _child(root, "--parent", "FR-001", "--stereotype", "agile", "--level", "epic")
        assert (d.get("stereotype"), d.get("level")) == ("agile", "epic"), r.stderr
        # parents with different stereotypes: the human chooses
        r, _ = _child(root, "--parent", "FR-002", "--parent", "FR-003")
        assert r.returncode == 2 and "different stereotypes" in r.stderr and "--stereotype" in r.stderr, r.stderr
        assert "FR-002-sea (use-case)" in r.stderr and "FR-003-epic (agile)" in r.stderr, r.stderr
        r, d = _child(root, "--parent", "FR-002", "--parent", "FR-003", "--stereotype", "agile")
        assert (d.get("stereotype"), d.get("level")) == ("agile", "feature"), r.stderr
        r, _ = _child(root, "--parent", "FR-099")
        assert r.returncode == 2 and "names no page" in r.stderr, r.stderr


def test_a_new_page_comes_with_the_rules_of_its_type_and_stereotype():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        shutil.copytree(REPO / "sys42" / "method", root / "sys42" / "method")
        (root / "sys42" / "spec" / "wiki").mkdir(parents=True)
        r = new_page("functional-requirement", "--title", "Order a book", "--stereotype", "use-case", root=root)
        assert r.returncode == 0, r.stderr
        # stdout stays the path alone: callers read it
        path = Path(r.stdout.strip()).as_posix()  # printed with the separators of the OS
        assert path.endswith("functional-requirements/FR-001-order-a-book.md"), r.stdout
        assert len(r.stdout.splitlines()) == 1, r.stdout
        folder = "From sys42/method/metamodel/"
        assert folder + "types/type.functional-requirement.md:" in r.stderr, r.stderr
        assert folder + "stereotypes/stereotype.functional-requirement.use-case.md:" in r.stderr, r.stderr
        assert "`supporting-actors:` every other actor" in r.stderr, r.stderr
        assert "## Derive use cases" not in r.stderr, r.stderr  # needed before the page, not for it
        # a heading of its own, and a stereotype without rules
        r = new_page("goal", "--title", "Sell more", "--stereotype", "objective", root=root)
        assert "## Writing an objective" in r.stderr, r.stderr
        r = new_page("domain-term", "--title", "Price", "--stereotype", "value-object", root=root)
        assert "type.domain-term.md" in r.stderr and "value-object.md" not in r.stderr, r.stderr
        r = new_page("goal", "--title", "x", "--stereotype", "vision", "--stdout", root=root)
        assert r.returncode == 0 and not r.stderr, r.stderr


if __name__ == "__main__":
    test_every_combination_assembles()
    test_level_blocks_follow_the_level()
    test_titles_round_trip_through_yaml()
    test_an_explicit_id_is_checked()
    test_a_project_default_applies_to_an_optional_stereotype()
    test_a_template_the_language_lacks_falls_back_to_english()
    test_a_child_inherits_the_stereotype_and_the_next_level()
    test_a_use_case_child_sits_below_its_parent_and_may_skip_a_level()
    test_an_explicit_stereotype_wins_and_asks_for_the_level()
    test_a_new_page_comes_with_the_rules_of_its_type_and_stereotype()
    print("ALL PASSED")
