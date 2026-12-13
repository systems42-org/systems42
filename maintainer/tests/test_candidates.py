"""`sys42/method/scripts/candidates.py` (FR-059) against a throwaway vault.
No pytest dependency. Needs PyYAML.

Run from the repository root:
    python3 maintainer/tests/test_candidates.py
"""
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SCRIPT = REPO / "sys42" / "method" / "scripts" / "candidates.py"


def page(root, folder, stem, type_name, body="", **fields):
    path = root / "sys42" / "spec" / "wiki" / folder
    path.mkdir(parents=True, exist_ok=True)
    lines = [f"id: {stem}", f"type: {type_name}", f"title: {stem} title", "status: draft"]
    lines = {line.split(":")[0]: line for line in lines}
    for key, value in fields.items():
        key = key.replace("_", "-")
        lines[key] = f"{key}: {value}"
    (path / f"{stem}.md").write_text("---\n" + "\n".join(lines.values()) + f"\n---\n{body}",
                                     encoding="utf-8")


def fr(root, stem, level="story", stereotype="agile", body="", **fields):
    page(root, "functional-requirements", stem, "functional-requirement", body,
         stereotype=stereotype, level=level, **fields)


USE_CASE = "\n## Main flow\n\n1. The user acts.\n\n## Extensions\n\n- 1a. It fails.\n"


def link(stem):
    return f'["[[{stem}]]"]'


def vault(root):
    fr(root, "FR-001", "feature")
    fr(root, "FR-002", parent=link("FR-001"))
    fr(root, "FR-003", parent=link("FR-001"), delivery="implemented")
    fr(root, "FR-004", parent=link("FR-001"), status="deprecated")
    fr(root, "FR-005", building_blocks=link("BB-001"))
    fr(root, "FR-006", building_blocks=link("BB-002"), delivery="outdated")
    fr(root, "FR-007", "sea", "use-case", body=USE_CASE, scope_building_block='"[[BB-001]]"',
       delivery="partial")
    fr(root, "FR-008")
    fr(root, "FR-009", delivery="removed", building_blocks=link("BB-001"))
    fr(root, "FR-010", "feature", building_blocks=link("BB-002"))
    fr(root, "FR-011", building_blocks=link("BB-003"))
    fr(root, "FR-012", "sea", "use-case", body=USE_CASE)
    fr(root, "FR-013", "fish", "use-case", body=USE_CASE, parent=link("FR-012"))
    fr(root, "FR-014", "sea", "use-case", body=USE_CASE)
    page(root, "building-blocks", "BB-001", "building-block",
         drivers='["[[FR-008]]", "[[GOAL-001]]"]')
    page(root, "building-blocks", "BB-002", "building-block", parent='"[[BB-001]]"')
    page(root, "building-blocks", "BB-003", "building-block")
    page(root, "roadmap", "RDM-001", "roadmap-entry", kind="deliverable",
         targets='[{to: "[[FR-001]]"}]')
    page(root, "roadmap", "RDM-002", "roadmap-entry", kind="deliverable",
         targets='[{to: "[[BB-002]]"}, {to: "[[FR-099]]"}]')
    page(root, "roadmap", "RDM-003", "roadmap-entry", kind="release", release_key='"1.0"',
         targets='[{to: "[[FR-007]]", slice: 1a}, {to: "[[FR-012]]"}, '
                 '{to: "[[FR-013]]", slice: 1a}, {to: "[[FR-014]]", slice: 9z}]')


def run(root, start):
    return subprocess.run([sys.executable, str(SCRIPT), "--root", str(root), start],
                          capture_output=True, text=True)


def sections(output):
    """{heading: {requirement id: line}}"""
    out, current = {}, None
    for line in output.splitlines():
        if line.startswith("## "):
            current = out.setdefault(line[3:].rsplit(" (", 1)[0], {})
        elif current is not None and line.startswith("- ") and line != "- none":
            current[line.split()[1]] = line
    return out


def _vault(fn):
    def wrapper():
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            vault(root)
            fn(root)
    wrapper.__name__ = fn.__name__
    return wrapper


@_vault
def test_entry_takes_targets_with_children(root):
    got = sections(run(root, "RDM-001").stdout)
    assert set(got["Open"]) == {"FR-002"}, got
    assert set(got["Done"]) == {"FR-003"}
    assert set(got["Not proposed"]) == {"FR-004"}
    assert "found by: child of FR-001" in got["Open"]["FR-002"]
    assert "status: draft" in got["Open"]["FR-002"]


@_vault
def test_release_proposes_only_the_assigned_slice(root):
    got = sections(run(root, "RDM-003").stdout)
    assert "[slice 1a only]" in got["Open"]["FR-007"], got
    assert "[slice" not in got["Open"]["FR-012"]
    # the parent is assigned whole; the child's own assignment still restricts it
    assert "[slice 1a only]" in got["Open"]["FR-013"], got


@_vault
def test_release_slice_that_no_longer_exists_is_warned_not_proposed(root):
    output = run(root, "RDM-003").stdout
    assert "FR-014" not in sections(output)["Open"], output
    assert "RDM-003: FR-014 slice 9z does not exist" in output, output
    assert "slice 9z only" not in output


@_vault
def test_block_reads_all_three_links_and_the_blocks_below(root):
    got = sections(run(root, "BB-001").stdout)
    assert set(got["Open"]) == {"FR-005", "FR-006", "FR-007", "FR-008"}, got
    assert "found by: building-blocks: BB-001" in got["Open"]["FR-005"]
    assert "found by: building-blocks: BB-002" in got["Open"]["FR-006"]
    assert "found by: scope-building-block: BB-001" in got["Open"]["FR-007"]
    assert "[slice" not in got["Open"]["FR-007"]
    assert "found by: drivers of BB-001" in got["Open"]["FR-008"]
    assert set(got["Not proposed"]) == {"FR-009"}
    assert set(got["Nothing to implement below"]) == {"FR-010"}


@_vault
def test_block_on_an_entry_counts_like_the_block(root):
    result = run(root, "RDM-002")
    got = sections(result.stdout)
    assert set(got["Open"]) == {"FR-006"}, got
    assert "RDM-002: target FR-099 has no page" in result.stdout


@_vault
def test_nothing_is_changed_and_other_pages_are_refused(root):
    before = {p: p.read_bytes() for p in root.rglob("*.md")}
    run(root, "BB-001")
    assert before == {p: p.read_bytes() for p in root.rglob("*.md")}
    result = run(root, "FR-001")
    assert result.returncode == 2 and "no roadmap entry or building block" in result.stderr


if __name__ == "__main__":
    failed = 0
    for name, test in list(globals().items()):
        if name.startswith("test_"):
            try:
                test()
                print(f"ok   {name}")
            except AssertionError as exc:
                failed += 1
                print(f"FAIL {name}: {exc}")
    sys.exit(1 if failed else 0)
