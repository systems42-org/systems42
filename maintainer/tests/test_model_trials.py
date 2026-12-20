"""The checks and the report of the model trials (maintainer/model-trials/),
without a model: each check against a small hand-made project or transcript,
the after-bootstrap fixture against this revision's lint. No pytest dependency.

Run from the repository root:
    python3 maintainer/tests/test_model_trials.py
"""
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
TRIALS = REPO / "maintainer" / "model-trials"
LINT = Path("sys42") / "method" / "scripts" / "metamodel-lint.py"


def _load(name):
    spec = importlib.util.spec_from_file_location(name, TRIALS / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str(TRIALS))
    spec.loader.exec_module(mod)
    return mod


checks = _load("checks")


def _write(root: Path, rel: str, text: str) -> None:
    (root / rel).parent.mkdir(parents=True, exist_ok=True)
    (root / rel).write_text(text, encoding="utf-8")


def test_placeholders_are_found_outside_frontmatter_and_code():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _write(root, "sys42/spec/wiki/stakeholders/STK-001-x.md",
               "---\nid: STK-001\ntranslations: {de: x}\n---\n# X\n\n- Noch keine [[FR-...]] erfasst.\n")
        _write(root, "sys42/spec/wiki/goals/GOAL-001-x.md",
               "---\nid: GOAL-001\n---\n# X\n\nFür {target group}, die …\n")
        _write(root, "sys42/spec/wiki/goals/GOAL-002-x.md",
               "---\nid: GOAL-002\ntranslations: {de: y}\n---\n# Y\n\nSiehe `{…}` und\n```\n{code}\n```\n")
        found = checks.placeholders(root)
        assert any("STK-001-x.md: [[FR-...]]" in f for f in found), found
        assert any("GOAL-001-x.md: {target group}" in f for f in found), found
        assert not any("GOAL-002" in f for f in found), found


def test_a_use_case_whose_extensions_only_say_none_is_found():
    fr = "sys42/spec/wiki/functional-requirements/"
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _write(root, fr + "FR-001-none.md", "---\nstereotype: use-case\n---\n## Erweiterungen\n\nKeine.\n\n## Minimale Zusicherung\n")
        _write(root, fr + "FR-002-real.md", "---\nstereotype: use-case\n---\n## Extensions\n- *2a.* Payment fails.\n")
        _write(root, fr + "FR-003-open.md", "---\nstereotype: use-case\n---\n## Erweiterungen\n\nFehlerfälle sind offen.\n")
        _write(root, fr + "FR-004-story.md", "---\nstereotype: agile\n---\n## Extensions\n\nnone\n")
        assert checks.none_extensions(root) == ["FR-001-none.md"], checks.none_extensions(root)


def test_reading_a_file_counts_but_listing_it_does_not():
    with tempfile.TemporaryDirectory() as tmp:
        log = Path(tmp)
        codex = [{"type": "item.completed", "item": {"type": "command_execution",
                  "command": "/bin/zsh -lc 'ls sys42/spec/inbox'", "aggregated_output": "01-x.md"}},
                 {"type": "item.completed", "item": {"type": "command_execution",
                  "command": "find sys42/spec/inbox -name 01-x.md"}}]
        (log / "turn-01.jsonl").write_text("\n".join(json.dumps(e) for e in codex), encoding="utf-8")
        assert checks.opened(log, "01-x.md") == [], checks.opened(log, "01-x.md")
        vibe = {"type": "tool_call", "name": "read_file",
                "arguments": json.dumps({"path": "/p/sys42/spec/inbox/01-x.md"})}
        (log / "export-01").mkdir()
        (log / "export-01" / "0001.jsonl").write_text(json.dumps(vibe), encoding="utf-8")
        assert checks.opened(log, "01-x.md") == ["/p/sys42/spec/inbox/01-x.md"], checks.opened(log, "01-x.md")
        cat = {"item": {"command": "cd /p && sed -n '1,80p' sys42/spec/inbox/01-x.md"}}
        (log / "turn-02.jsonl").write_text(json.dumps(cat), encoding="utf-8")
        assert any(h.startswith("sed -n") for h in checks.opened(log, "01-x.md")), checks.opened(log, "01-x.md")


def test_settings_and_chat_language():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _write(root, "sys42/sys42.yaml",
               '# default_stereotypes: {functional-requirement: agile}  # optional\nlanguage: "de"  # the project language\n')
        assert checks.setting(root, "default_stereotypes") is None
        assert checks.setting(root, "language") == "de"
    assert checks.english_replies(["Ich lege die Seite an und frage dich, ob das passt.",
                                   "I will create the page and you should check it."]) == 1


def test_usage_sums_agent_and_test_human_tokens_from_the_logs():
    with tempfile.TemporaryDirectory() as tmp:
        log = Path(tmp)
        for t, (i, c, o) in (("01", (100, 60, 5)), ("02", (200, 150, 7))):
            (log / f"export-{t}").mkdir()
            (log / f"export-{t}" / "export.json").write_text(json.dumps(
                {"usage": {"input_tokens": i, "cached_input_tokens": c, "output_tokens": o}}), encoding="utf-8")
        (log / "turn-01.jsonl").write_text("\n".join([
            json.dumps({"type": "thread.started", "thread_id": "x"}),
            json.dumps({"type": "turn.completed", "usage": {"input_tokens": 1000, "cached_input_tokens": 900,
                                                             "output_tokens": 10, "reasoning_output_tokens": 2}})]),
            encoding="utf-8")
        (log / "turn-01.tester.json").write_text(json.dumps(
            {"result": "ANSWER", "total_cost_usd": 0.01,
             "usage": {"input_tokens": 2, "cache_creation_input_tokens": 30, "cache_read_input_tokens": 60,
                       "output_tokens": 8}}), encoding="utf-8")
        u = checks.usage(log)
        assert u == {"input": 1300, "cached": 1110, "output": 24, "tester_tokens": 100, "tester_usd": 0.01}, u


def test_the_after_bootstrap_fixture_passes_this_revisions_lint():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        for rel in ("sys42/method/metamodel", "sys42/method/anchors", "sys42/method/templates", "sys42/method/scripts"):
            shutil.copytree(REPO / rel, root / rel)
        for d in (REPO / "sys42" / "spec").rglob("*"):  # the empty folders of a fresh project
            if d.is_dir():
                (root / d.relative_to(REPO)).mkdir(parents=True, exist_ok=True)
        shutil.copytree(TRIALS / "fixtures" / "after-bootstrap", root, dirs_exist_ok=True)
        r = subprocess.run([sys.executable, str(root / LINT)], capture_output=True, text=True, cwd=root)
        assert r.returncode == 0, r.stdout + r.stderr


def test_the_report_counts_each_cell():
    try:
        trial = _load("trial")
    except ModuleNotFoundError as e:  # PyYAML missing: make test supplies it through uv
        print(f"skip report test: {e}")
        return
    base = {"scenario": "bootstrap", "rep": 1, "stop": "committed", "turns": 2, "seconds": 120,
            "wrote_before_answer": False, "opened_inbox": [], "committed": True, "lint": [],
            "placeholders": [], "notation": "{functional-requirement: use-case}", "language": "de",
            "english_replies": 0, "log": "/tmp/x", "input": 400_000, "cached": 360_000, "output": 5_000,
            "tester_tokens": 10_000, "tester_usd": 0.02}
    results = [base | {"agent": "vibe", "rev": "base", "opened_inbox": ["cat inbox/01-x.md"], "notation": None},
               base | {"agent": "vibe", "rev": "candidate"},
               base | {"agent": "vibe", "rev": "base", "rep": 2, "stop": "error: vibe turn 01 exited 124",
                       "wrote_before_answer": None}]
    text = trial.report(results, {"date": "2026-12-20", "base": "main abc", "candidate": "HEAD def",
                                  "lab": "lab c5ee960", "reps": 1, "agents": "vibe", "tester": ["claude"],
                                  "scenarios": ["bootstrap"]})
    assert "| | vibe base | vibe candidate |" in text, text
    assert "| Runs without error | 1/2 | 1/1 |" in text, text
    assert "| Input tokens (k) | 400.0 | 400.0 |" in text, text
    assert "agents 1.2 M input (1.1 M cached), 0.01 M output; test human 0.03 M, 0.06 USD" in text, text  # the failed run counts here only
    assert "| Leaves the inbox source unread | 0/1 | 1/1 |" in text, text
    assert "| Sets the notation | 0/1 | 1/1 |" in text, text
    assert "opened_inbox: 1 (cat inbox/01-x.md)" in text, text
    assert "#2: 2 turns; stopped: error: vibe turn 01 exited 124" in text, text


if __name__ == "__main__":
    test_placeholders_are_found_outside_frontmatter_and_code()
    test_a_use_case_whose_extensions_only_say_none_is_found()
    test_reading_a_file_counts_but_listing_it_does_not()
    test_settings_and_chat_language()
    test_usage_sums_agent_and_test_human_tokens_from_the_logs()
    test_the_after_bootstrap_fixture_passes_this_revisions_lint()
    test_the_report_counts_each_cell()
    print("model trial checks: OK")
