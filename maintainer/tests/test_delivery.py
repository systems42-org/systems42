"""`sys42/method/scripts/delivery.py` (FR-031, FR-032) against a throwaway Git
repository: the baseline is found and the right content is compared. No pytest
dependency.

Run from the repository root:
    python3 maintainer/tests/test_delivery.py
"""
import os
import runpy
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SCRIPT = REPO / "sys42" / "method" / "scripts" / "delivery.py"
MIGRATION = SCRIPT.parent.parent / "migrations" / "0.8-to-9.py"
ENV = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@localhost",
       "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@localhost"}

PAGE = """---
id: FR-001
type: functional-requirement
title: Ship orders
stereotype: agile
level: story
delivery: implemented
delivery-checked: 2026-10-28T10:00:00+01:00
---

# Ship orders

As a customer I want my order shipped.

Example rule:
delivery: next-day
"""


class Vault:
    def __init__(self, root: Path):
        self.root = root
        self.wiki = root / "sys42" / "spec" / "wiki" / "functional-requirements"
        self.wiki.mkdir(parents=True)
        self.git("init", "-q")

    def git(self, *args):
        subprocess.run(["git", "-C", str(self.root), *args], check=True, env=ENV,
                       capture_output=True)

    def commit(self, msg):
        self.git("add", "-A")
        self.git("commit", "-q", "-m", msg)

    def check(self, *args):
        r = subprocess.run([sys.executable, str(SCRIPT), "--root", str(self.root), *args],
                           capture_output=True, text=True)
        assert "Traceback" not in r.stderr, r.stderr
        return r.stdout


def _vault(fn):
    with tempfile.TemporaryDirectory() as tmp:
        fn(Vault(Path(tmp)))


def test_page_added_with_delivery_is_its_own_baseline():
    def run(v):
        (v.wiki / "FR-001-ship-orders.md").write_text(PAGE, encoding="utf-8")
        v.commit("add FR-001 already delivered")
        out = v.check("--dry-run")
        assert out.startswith("OK FR-001"), out
    _vault(run)


def test_body_lines_that_look_like_delivery_fields_are_content():
    def run(v):
        page = v.wiki / "FR-001-ship-orders.md"
        page.write_text(PAGE, encoding="utf-8")
        v.commit("add")
        page.write_text(PAGE.replace("delivery: next-day", "delivery: same-day"), encoding="utf-8")
        out = v.check("--dry-run")
        assert out.startswith("DRIFT FR-001"), out
        assert "+delivery: same-day" in out, out
    _vault(run)


def test_drift_marks_outdated_and_keeps_the_baseline():
    def run(v):
        page = v.wiki / "FR-001-ship-orders.md"
        page.write_text(PAGE, encoding="utf-8")
        v.commit("add")
        page.write_text(PAGE.replace("shipped.", "shipped today."), encoding="utf-8")
        assert v.check().startswith("DRIFT FR-001"), "first run"
        assert "delivery: outdated" in page.read_text(encoding="utf-8")
        v.commit("inspect marks outdated")
        out = v.check()
        assert "already outdated" in out, out
    _vault(run)


def test_marking_outdated_changes_only_the_delivery_line():
    def run(v):
        page = v.wiki / "FR-001-ship-orders.md"
        page.write_text(PAGE, encoding="utf-8")
        v.commit("add")
        drifted = PAGE.replace("shipped.", "shipped today.")
        page.write_text(drifted, encoding="utf-8")
        assert v.check().startswith("DRIFT FR-001"), "first run"
        expected = drifted.replace("delivery: implemented", "delivery: outdated")
        assert page.read_text(encoding="utf-8") == expected, page.read_text(encoding="utf-8")
    _vault(run)


def test_renamed_page_keeps_its_baseline():
    def run(v):
        old = v.wiki / "FR-001-ship-orders.md"
        old.write_text(PAGE, encoding="utf-8")
        v.commit("add")
        v.git("mv", str(old), str(v.wiki / "FR-001-ship-all-orders.md"))
        v.commit("rename only")
        out = v.check("--dry-run")
        assert out.startswith("OK FR-001"), out
        new = v.wiki / "FR-001-ship-all-orders.md"
        new.write_text(PAGE.replace("shipped.", "shipped fast."), encoding="utf-8")
        out = v.check("--dry-run")
        assert out.startswith("DRIFT FR-001"), out
    _vault(run)


USE_CASE = """---
id: UC-001
type: functional-requirement
title: Order goods
stereotype: use-case
level: sea
delivery: implemented
delivery-checked: 2026-10-28T10:00:00+01:00
---

# Order goods
"""


def test_outdated_refining_story_reports_the_use_case():
    def run(v):
        (v.wiki / "UC-001-order-goods.md").write_text(USE_CASE, encoding="utf-8")
        story = v.wiki / "FR-001-ship-orders.md"
        story.write_text(PAGE.replace("level: story\n", "level: story\nparent: [\"[[UC-001-order-goods]]\"]\n"),
                         encoding="utf-8")
        v.commit("add use case and refining story")
        assert "REVIEW" not in v.check("--dry-run")
        story.write_text(story.read_text(encoding="utf-8").replace("shipped.", "shipped today."),
                         encoding="utf-8")
        out = v.check("--dry-run", "FR-001")
        assert "DRIFT FR-001" in out, out
        assert "REVIEW UC-001: refining story FR-001 is outdated" in out, out
        assert "delivery: implemented" in (v.wiki / "UC-001-order-goods.md").read_text(encoding="utf-8")
    _vault(run)


def _uc_with_story(v, parent_link="[[UC-001-order-goods]]"):
    (v.wiki / "UC-001-order-goods.md").write_text(USE_CASE, encoding="utf-8")
    story = v.wiki / "FR-001-ship-orders.md"
    story.write_text(PAGE.replace("level: story\n", f'level: story\nparent: ["{parent_link}"]\n'),
                     encoding="utf-8")
    v.commit("add use case and refining story")
    return story


def test_path_qualified_parent_link_still_finds_the_story():
    def run(v):
        story = _uc_with_story(v, "[[sys42/spec/wiki/functional-requirements/UC-001-order-goods|order]]")
        story.write_text(story.read_text(encoding="utf-8").replace("shipped.", "shipped today."),
                         encoding="utf-8")
        out = v.check("--dry-run", "FR-001")
        assert "REVIEW UC-001: refining story FR-001 is outdated" in out, out
    _vault(run)


def test_targeted_use_case_check_includes_its_stories():
    def run(v):
        story = _uc_with_story(v)
        story.write_text(story.read_text(encoding="utf-8").replace("shipped.", "shipped today."),
                         encoding="utf-8")
        out = v.check("--dry-run", "UC-001")
        assert "DRIFT FR-001" in out, out
        assert "REVIEW UC-001" in out, out
    _vault(run)


def test_targeted_check_ignores_unrelated_use_cases():
    def run(v):
        story = _uc_with_story(v)
        other = v.wiki / "FR-002-other.md"
        other.write_text(PAGE.replace("id: FR-001", "id: FR-002").replace("Ship orders", "Refund payments")
                         .replace("my order shipped", "a refund paid out").replace("customer", "buyer")
                         .replace("Example rule:\ndelivery: next-day", "Unrelated body text."),
                         encoding="utf-8")
        v.commit("add unrelated story")
        story.write_text(story.read_text(encoding="utf-8").replace("shipped.", "shipped today."),
                         encoding="utf-8")
        assert "marked outdated" in v.check("FR-001")
        v.commit("story drifted")
        out = v.check("--dry-run", "FR-002")
        assert out.startswith("OK FR-002") and "REVIEW" not in out, out
    _vault(run)


def test_the_stereotype_migration_is_no_drift():
    """DR-044 point 28: a baseline from before migrate-stereotypes is compared
    as the migration would have rewritten it, for every stereotype; any
    other change still drifts."""
    def run(v):
        page = v.wiki / "FR-001-ship-orders.md"
        old = PAGE.replace("stereotype: agile", "notation: use-case").replace("level: story", "level: sea") \
                  .replace("delivery: implemented", "delivery: partial")
        page.write_text(old, encoding="utf-8")
        v.commit("delivered before the migration")
        page.write_text(old.replace("notation: use-case", "stereotype: use-case"), encoding="utf-8")
        v.commit("migrate-stereotypes")
        out = v.check("--dry-run")
        assert out.startswith("OK FR-001"), out
        page.write_text(page.read_text(encoding="utf-8").replace("shipped.", "shipped today."), encoding="utf-8")
        out = v.check("--dry-run")
        assert out.startswith("DRIFT FR-001") and "notation" not in out, out
    _vault(run)


def test_retired_release_field_is_no_drift_but_requirement_edits_are():
    def run(v):
        page = v.wiki / "FR-001-ship-orders.md"
        old = PAGE.replace("level: story\n", "level: story\nrelease: v1.0\n")
        page.write_text(old, encoding="utf-8")
        v.commit("record delivery before roadmap migration")
        page.write_text(old.replace("release: v1.0", "release: v1.1"), encoding="utf-8")
        assert v.check("--dry-run").startswith("DRIFT FR-001")
        page.write_text(PAGE, encoding="utf-8")
        v.commit("migrate release assignment")
        assert v.check("--dry-run").startswith("OK FR-001")
        page.write_text(PAGE.replace("shipped.", "shipped today."), encoding="utf-8")
        out = v.check("--dry-run")
        assert out.startswith("DRIFT FR-001") and "+As a customer" in out, out
    _vault(run)


def test_a_moved_folder_in_a_link_is_no_drift():
    """FR-032: inside sys42/spec/ a link counts by file name, anchor and text."""
    record = "[round 1](../../raw/sources/SRC-063-language.md#closing-round)"
    moved = record.replace("raw/", "archive/")
    code = "[code](../../../../src/billing/config.py)"
    url = "[site](https://example.org/raw/a.md)"
    same = [
        (record, moved),
        ("[original](../../raw/captured/notes.md)", "[original](../../archive/captured/notes.md)"),
        ("[note](../../raw/notes.md)", "[note](../../inbox/notes.md)"),
        ("[[raw/sources/SRC-063-language#Closing round|r]]", "[[SRC-063-language#Closing round|r]]"),
        ("[[spec/raw/notes.md]]", "[[spec/inbox/notes.md]]"),
        ("[[../../raw/sources/SRC-063-language]]", "[[SRC-063-language]]"),
        ("[scan](<../../raw/captured/a scan.md>)", "[scan](<../../archive/captured/a scan.md>)"),
        ("[pdf](<../../archive/captured/Old scans/a.pdf>)", "[pdf](<../../archive/captured/New scans/a.pdf>)"),
    ]
    drift = [
        (record, moved.replace("SRC-063", "SRC-064")),
        (record, moved.replace("#closing-round", "#summary")),
        (record, moved.replace("round 1", "round 2")),
        (record, record.replace("../../raw/sources", "../../../../docs")),
        (code, code.replace("billing", "shipping")),
        (url, url.replace("raw/", "archive/")),
        ("[site](<https://example.org/raw/b.md>)", "[site](<https://example.org/archive/b.md>)"),
        ("[[../../../docs/a.md]]", "[[../../../examples/a.md]]"),
        ("[[raw/sources/SRC-063-language]]", "[[SRC-064-language]]"),
        ("[[raw/sources/SRC-063-language#A]]", "[[SRC-063-language#B]]"),
        ("[[method/anchors/PAM]]", "[[custom/anchors/PAM]]"),
    ]

    def run(v):
        page = v.wiki / "FR-001-ship-orders.md"
        links = list(dict.fromkeys(old for old, _ in same + drift))
        base = PAGE + "".join(f"\n{link}\n" for link in links)
        page.write_text(base, encoding="utf-8")
        v.commit("deliver")
        for old, new in same:
            page.write_text(base.replace(old, new), encoding="utf-8")
            assert v.check("--dry-run").startswith("OK FR-001"), (old, new)
        for old, new in drift:
            page.write_text(base.replace(old, new), encoding="utf-8")
            out = v.check("--dry-run")
            assert out.startswith("DRIFT FR-001") and f"+{new}" in out, (old, new, out)
    _vault(run)


def test_the_metamodel_9_migration_is_no_drift():
    """The links as the released step 0.8-to-9 really rewrites them."""
    def run(v):
        page = v.wiki / "FR-001-ship-orders.md"
        old = PAGE + """
[round 1](../../raw/sources/SRC-063-language.md#closing-round), [original](../../raw/captured/notes.md),
[note](../../raw/notes.md), [[raw/sources/SRC-063-language#Closing round|r]], [[spec/raw/notes.md]]
"""
        page.write_text(old, encoding="utf-8")
        v.commit("deliver")
        new = runpy.run_path(str(MIGRATION))["rewrite_text"](old)
        assert "raw/" not in new, new
        page.write_text(new, encoding="utf-8")
        out = v.check("--dry-run")
        assert out.startswith("OK FR-001"), out
    _vault(run)


def test_links_of_a_moved_page_are_no_drift():
    """The page moves one level down, so each relative link is written anew."""
    def run(v):
        old_page = v.root / "sys42/spec/FR-001-ship-orders.md"
        old_page.write_text(PAGE + "\n[term](wiki/domain-terms/DT-001-order.md)"
                            " and [code](../../src/ship.py)\n", encoding="utf-8")
        v.commit("deliver")
        page = v.wiki / old_page.name
        old_page.rename(page)
        moved = PAGE + "\n[term](../domain-terms/DT-001-order.md) and [code](../../../../src/ship.py)\n"
        page.write_text(moved, encoding="utf-8")
        v.commit("move the page")
        out = v.check("--dry-run")
        assert out.startswith("OK FR-001"), out
        page.write_text(moved.replace("src/ship.py", "src/bill.py"), encoding="utf-8")
        assert v.check("--dry-run").startswith("DRIFT FR-001")
    _vault(run)


def test_outdated_without_drift_is_reported_and_not_restored():
    def run(v):
        page = v.wiki / "FR-001-ship-orders.md"
        page.write_text(PAGE, encoding="utf-8")
        v.commit("deliver")
        outdated = PAGE.replace("delivery: implemented", "delivery: outdated")
        page.write_text(outdated, encoding="utf-8")
        v.commit("marked outdated")
        r = subprocess.run([sys.executable, str(SCRIPT), "--root", str(v.root)],
                           capture_output=True, text=True)
        assert r.stdout.startswith("REVIEW FR-001") and r.returncode == 1, r
        assert page.read_text(encoding="utf-8") == outdated
        page.write_text(PAGE.replace("10:00:00", "12:00:00"), encoding="utf-8")
        v.commit("a human confirms")
        assert v.check().startswith("OK FR-001")
    _vault(run)


if __name__ == "__main__":
    test_page_added_with_delivery_is_its_own_baseline()
    test_body_lines_that_look_like_delivery_fields_are_content()
    test_drift_marks_outdated_and_keeps_the_baseline()
    test_marking_outdated_changes_only_the_delivery_line()
    test_renamed_page_keeps_its_baseline()
    test_outdated_refining_story_reports_the_use_case()
    test_path_qualified_parent_link_still_finds_the_story()
    test_targeted_use_case_check_includes_its_stories()
    test_targeted_check_ignores_unrelated_use_cases()
    test_the_stereotype_migration_is_no_drift()
    test_retired_release_field_is_no_drift_but_requirement_edits_are()
    test_a_moved_folder_in_a_link_is_no_drift()
    test_the_metamodel_9_migration_is_no_drift()
    test_links_of_a_moved_page_are_no_drift()
    test_outdated_without_drift_is_reported_and_not_restored()
    print("ALL PASSED")
