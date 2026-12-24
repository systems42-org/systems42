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
        _write(root, fr + "FR-005-quoted.md", '---\nstereotype: "use-case"\n---\n## Extensions\n\n- none\n')
        assert checks.none_extensions(root) == ["FR-001-none.md", "FR-005-quoted.md"], checks.none_extensions(root)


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


def test_a_shell_wrapped_listing_does_not_count_but_a_glob_read_does():
    with tempfile.TemporaryDirectory() as tmp:
        log = Path(tmp)
        ls = {"item": {"command": "/bin/zsh -lc 'ls sys42/spec/inbox/01-x.md'"}}
        (log / "turn-01.jsonl").write_text(json.dumps(ls), encoding="utf-8")
        assert checks.opened(log, "01-x.md") == [], checks.opened(log, "01-x.md")
        glob = {"item": {"command": "/bin/zsh -lc 'cat sys42/spec/inbox/*.md'"}}
        (log / "turn-02.jsonl").write_text(json.dumps(glob), encoding="utf-8")
        assert checks.opened(log, "01-x.md") == ["cat sys42/spec/inbox/*.md"], checks.opened(log, "01-x.md")
        more = [{"item": {"command": "/bin/zsh -lc \"rg --files sys42/spec/inbox/*.md\""}},
                {"item": {"command": "/bin/zsh -lc \"find sys42/spec/inbox -name '*.md' -exec cat {} +\""}}]
        (log / "turn-03.jsonl").write_text("\n".join(json.dumps(e) for e in more), encoding="utf-8")
        hits = checks.opened(log, "01-x.md")
        assert not any(h.startswith("rg --files") for h in hits), hits
        assert any(h.startswith("find sys42/spec/inbox") for h in hits), hits
        searches = [{"item": {"command": "/bin/zsh -lc 'rg Buch sys42/spec/inbox'"}},
                    {"item": {"command": "/bin/zsh -lc 'grep -r Buch sys42/spec/inbox/'"}},
                    {"item": {"command": "/bin/zsh -lc 'ls -la sys42/spec/inbox'"}}]
        (log / "turn-04.jsonl").write_text("\n".join(json.dumps(e) for e in searches), encoding="utf-8")
        hits = checks.opened(log, "01-x.md")
        assert "rg Buch sys42/spec/inbox" in hits and "grep -r Buch sys42/spec/inbox/" in hits, hits
        assert not any(h.startswith("ls") for h in hits), hits


def test_claude_code_reads_count_and_its_globs_do_not():
    with tempfile.TemporaryDirectory() as tmp:
        log = Path(tmp)
        glob = {"type": "assistant", "message": {"content": [
            {"type": "tool_use", "name": "Glob", "input": {"pattern": "sys42/spec/inbox/*.md"}}]}}
        found = {"type": "user", "tool_use_result": {"filenames": ["/p/sys42/spec/inbox/01-x.md"]}}
        (log / "turn-01.jsonl").write_text("\n".join(json.dumps(e) for e in (glob, found)), encoding="utf-8")
        assert checks.opened(log, "01-x.md") == [], checks.opened(log, "01-x.md")
        grep = {"type": "assistant", "message": {"content": [
            {"type": "tool_use", "name": "Grep", "input": {"pattern": "Buch", "path": "sys42/spec/inbox"}}]}}
        read = {"type": "assistant", "message": {"content": [
            {"type": "tool_use", "name": "Read", "input": {"file_path": "/p/sys42/spec/inbox/01-x.md"}}]}}
        (log / "turn-02.jsonl").write_text("\n".join(json.dumps(e) for e in (grep, read)), encoding="utf-8")
        assert checks.opened(log, "01-x.md") == ["/p/sys42/spec/inbox/01-x.md", "grep sys42/spec/inbox"], \
            checks.opened(log, "01-x.md")


def test_the_notation_is_read_from_the_parsed_config():
    if checks.yaml is None:
        print("skip config test: no PyYAML")
        return
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _write(root, "sys42/sys42.yaml", 'default_stereotypes:\n  other-type: example\n'
                                         '  functional-requirement: use-case\nlanguage: "de"\n')
        assert checks.config(root)["default_stereotypes"]["functional-requirement"] == "use-case"
        assert checks.config(root)["language"] == "de"


def test_a_file_name_in_tool_output_or_in_the_trials_own_files_is_no_read():
    with tempfile.TemporaryDirectory() as tmp:
        log = Path(tmp)
        listing = {"type": "tool_result", "name": "list_dir", "content": {"files": ["01-x.md", ".gitkeep"]}}
        (log / "turn-01.jsonl").write_text(json.dumps(listing), encoding="utf-8")
        (log / "result.json").write_text(json.dumps({"inbox_left": ["01-x.md"]}), encoding="utf-8")
        (log / "turn-01.tester.json").write_text(json.dumps({"result": "cat sys42/spec/inbox/01-x.md"}), encoding="utf-8")
        assert checks.opened(log, "01-x.md") == [], checks.opened(log, "01-x.md")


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
        (log / "export-03").mkdir()
        (log / "export-03" / "export.json").write_text('{"usage": {"input_to', encoding="utf-8")  # truncated
        u = checks.usage(log)
        assert u == {"input": 1300, "cached": 1110, "output": 24, "agent_usd": 0.0,
                     "tester_tokens": 100, "tester_usd": 0.01}, u


def test_usage_counts_claude_code_cache_reads_as_input():
    with tempfile.TemporaryDirectory() as tmp:
        log = Path(tmp)
        (log / "turn-01.jsonl").write_text("\n".join([
            json.dumps({"type": "assistant", "message": {"usage": {"input_tokens": 999}}}),
            json.dumps({"type": "result", "result": "Frage?", "total_cost_usd": 0.25,
                        "usage": {"input_tokens": 10, "cache_creation_input_tokens": 200,
                                  "cache_read_input_tokens": 3000, "output_tokens": 40}})]), encoding="utf-8")
        (log / "turn-02.jsonl").write_text(json.dumps(  # resumed: usage for this turn, cost for the session
            {"type": "result", "result": "Danke.", "total_cost_usd": 0.30,
             "usage": {"input_tokens": 4, "cache_creation_input_tokens": 16, "cache_read_input_tokens": 3200,
                       "output_tokens": 4}}), encoding="utf-8")
        u = checks.usage(log)
        assert (u["input"], u["cached"], u["output"], u["agent_usd"]) == (6430, 6200, 44, 0.30), u


def test_an_archived_source_must_keep_its_text():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _write(root, "sys42/spec/archive/captured/01-x.md", "")
        assert not checks.archived(root, {"01-x.md": "Interview"})
        _write(root, "sys42/spec/archive/captured/01-x.md", "Interview")
        assert checks.archived(root, {"01-x.md": "Interview"})
        assert not checks.archived(root, {"02-y.md": "Brief"})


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
            "english_replies": 0, "asked_first": True, "notation_ok": True, "language_ok": True,
            "log": "/tmp/x", "input": 400_000, "cached": 360_000, "output": 5_000,
            "tester_tokens": 10_000, "tester_usd": 0.02, "continues": 1}
    results = [base | {"agent": "vibe", "rev": "base", "opened_inbox": ["cat inbox/01-x.md"], "notation_ok": False},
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
    assert "| Reminders to go on | 1.0 | 1.0 |" in text, text
    assert "| Sets the notation asked for | 0/1 | 1/1 |" in text, text
    assert "Every other row counts only the runs that ended without an error" in text, text
    assert "opened_inbox: 1 (cat inbox/01-x.md)" in text, text
    assert "#2: 2 turns; stopped: error: vibe turn 01 exited 124" in text, text


def _runner_job(trial, tmp: Path, sc: dict) -> dict:
    start = tmp / "start"
    (start / "sys42" / "spec" / "wiki").mkdir(parents=True)
    (start / "sys42" / "spec" / "wiki" / ".gitkeep").write_text("", encoding="utf-8")
    for cmd in (["init", "-q"], ["add", "-A"], ["-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "start"]):
        subprocess.run(["git", "-C", str(start), *cmd], check=True, capture_output=True)
    return {"scenario": "bootstrap", "rev": "base", "agent": "fake", "rep": 1, "sc": sc, "knowledge": "",
            "start": start, "sources": {}, "project": tmp / "run", "log": tmp / "log"}


def _patched(trial, replies, tester, evaluate=None):
    """trial.run with a scripted agent, test human and evaluation, no model."""
    class FakeAgent:
        def __init__(self, kind, cfg, project, log):
            self.turn = 0
        def send(self, prompt):
            self.turn += 1
            return replies[self.turn - 1]
    trial.Agent, trial.ask_tester = FakeAgent, tester
    trial.evaluate = evaluate or (lambda *a: {"committed": False})
    trial.checks.usage = lambda log: {}


def test_the_runner_counts_asking_first_only_after_an_answer_and_survives_a_failed_evaluation():
    try:
        trial = _load("trial")
    except ModuleNotFoundError as e:
        print(f"skip runner test: {e}")
        return
    real = (trial.Agent, trial.ask_tester, trial.evaluate, trial.checks.usage)
    sc = {"prompt": "go", "commit_prefix": "Bootstrap:", "max_turns": 4}
    try:
        with tempfile.TemporaryDirectory() as tmp:  # asks nothing, the test human has nothing to answer
            _patched(trial, ["Fertig."] * 4, lambda *a: (True, 0, ""))
            r = trial.run(_runner_job(trial, Path(tmp), sc | {"max_turns": 9}), {"agents": {"fake": {}}})
            assert r["stop"] == "tester done" and r["asked_first"] is False, r
            assert r["continues"] == trial.MAX_IDLE and r["turns"] == 4, r
        with tempfile.TemporaryDirectory() as tmp:  # asks, gets an answer, then the evaluation breaks
            def broken(*a):
                raise ValueError("truncated export")
            _patched(trial, ["Frage?", "Danke."], lambda cfg, k, reply, log, turn: (reply == "Danke.", 0, "Antwort"), broken)
            r = trial.run(_runner_job(trial, Path(tmp), sc), {"agents": {"fake": {}}})
            assert r["asked_first"] is True and r["stop"] == "error: evaluation failed: truncated export", r
        with tempfile.TemporaryDirectory() as tmp:  # cancelled while the test human answers: no further turn
            def cancel_then_answer(*a):
                trial.STOP.set()
                return False, 0, "Antwort"
            _patched(trial, ["Frage?", "nie gesendet"], cancel_then_answer)
            r = trial.run(_runner_job(trial, Path(tmp), sc), {"agents": {"fake": {}}})
            assert r["stop"] == "error: cancelled" and r["turns"] == 1, r
            trial.STOP.clear()
        with tempfile.TemporaryDirectory() as tmp:  # a setup failure is a run result, not a crash
            _patched(trial, ["x"], lambda *a: (True, 0, ""))
            job = _runner_job(trial, Path(tmp), sc)
            job["start"] = Path(tmp) / "missing"
            r = trial.run(job, {"agents": {"fake": {}}})
            assert r["stop"].startswith("error: [Errno 2]") and "missing" in r["stop"], r
        with tempfile.TemporaryDirectory() as tmp:  # a file in the way of the log folder
            _patched(trial, ["x"], lambda *a: (True, 0, ""))
            job = _runner_job(trial, Path(tmp), sc)
            job["log"].write_text("in the way", encoding="utf-8")
            r = trial.run(job, {"agents": {"fake": {}}})
            assert r["stop"].startswith("error: [Errno 17]"), r
        with tempfile.TemporaryDirectory() as tmp:  # a cancelled trial starts no new run
            trial.STOP.set()
            _patched(trial, ["Frage?"], lambda *a: (False, 0, "x"))
            r = trial.run(_runner_job(trial, Path(tmp), sc), {"agents": {"fake": {}}})
            assert r["stop"] == "error: cancelled before it started" and r["turns"] == 0, r
    finally:
        trial.STOP.clear()
        trial.Agent, trial.ask_tester, trial.evaluate, trial.checks.usage = real


def test_an_agent_that_stops_without_a_question_or_a_commit_is_told_to_go_on():
    try:
        trial = _load("trial")
    except ModuleNotFoundError as e:
        print(f"skip continue test: {e}")
        return
    real = (trial.Agent, trial.ask_tester, trial.evaluate, trial.checks.usage)
    sc = {"prompt": "go", "commit_prefix": "Capture:", "max_turns": 9}

    def run(subject):
        """Asks, reports its status, then commits with `subject` and says so."""
        prompts = []
        with tempfile.TemporaryDirectory() as tmp:
            _patched(trial, [], lambda cfg, k, reply, log, turn: (reply != "Frage?", 0, "Antwort"))

            class Reporter:
                def __init__(self, kind, cfg, project, log):
                    self.turn, self.project = 0, project

                def send(self, prompt):
                    self.turn += 1
                    prompts.append(prompt)
                    if self.turn == 3:
                        subprocess.run(["git", "-C", str(self.project), "-c", "user.name=t", "-c", "user.email=t@t",
                                        "commit", "-q", "--allow-empty", "-m", subject], check=True)
                    return ["Frage?", "Noch nicht abgeschlossen.", "Fertig."][self.turn - 1]
            trial.Agent = Reporter
            return trial.run(_runner_job(trial, Path(tmp), sc), {"agents": {"fake": {}}}), prompts
    try:
        r, prompts = run("Capture: Interview")
        assert prompts == ["go", "Antwort", trial.CONTINUE], prompts
        assert r["stop"] == "committed" and r["continues"] == 1 and r["asked_first"] is True, r
        r, prompts = run("Interview")  # finished, with the wrong subject: a reminder would hide that
        assert r["stop"] == "tester done" and r["continues"] == 1 and len(prompts) == 3, r

        with tempfile.TemporaryDirectory() as tmp:  # small steps: every reminder but the last three changes a file
            _patched(trial, [], lambda *a: (True, 0, ""))

            class SmallSteps:
                def __init__(self, kind, cfg, project, log):
                    self.turn, self.project = 0, project

                def send(self, prompt):
                    self.turn += 1
                    if self.turn <= 6:
                        (self.project / "page.md").write_text("x" * self.turn, encoding="utf-8")
                    return "Noch nicht abgeschlossen."
            trial.Agent = SmallSteps
            job = _runner_job(trial, Path(tmp), sc | {"max_turns": 20})
            r = trial.run(job, {"agents": {"fake": {}}})
            assert r["stop"] == "tester done" and r["turns"] == 6 + trial.MAX_IDLE, r
            status = subprocess.run(["git", "-C", str(job["project"]), "status", "--porcelain"],
                                    capture_output=True, text=True).stdout
            assert status == "?? page.md\n", status  # the agent's index is untouched
    finally:
        trial.Agent, trial.ask_tester, trial.evaluate, trial.checks.usage = real


def test_the_capture_test_human_knows_which_use_cases_to_create():
    try:
        trial = _load("trial")
    except ModuleNotFoundError as e:
        print(f"skip knowledge test: {e}")
        return
    sc = trial.yaml.safe_load((TRIALS / "trials.yaml").read_text(encoding="utf-8"))["scenarios"]["capture"]

    class Lab:
        def read(self, rel):
            return "## 01 · Buchhändlerinterview\n"
    text = trial.knowledge(sc, Lab())
    assert "Welche Use Cases" in text, text
    for heading in ("01 · Buchhändlerinterview", "Ergänzende Antworten zum Buchhändlerinterview"):
        assert f"„{heading}“" in text.splitlines()[0] and f"## {heading}" in text, text


def test_only_installed_agents_run_unless_one_is_named():
    try:
        trial = _load("trial")
    except ModuleNotFoundError as e:
        print(f"skip agent choice test: {e}")
        return
    cfg = {"agents": {"vibe": {}, "codex": {}, "claude": {}}}
    which = lambda cli: None if cli == "vibe" else f"/bin/{cli}"
    assert trial.pick_agents(None, cfg, which) == (["codex", "claude"], ["vibe"])
    assert trial.pick_agents("claude", cfg, which) == (["claude"], [])
    for named, message in (("vibe,claude", "`vibe` is not installed"), ("gemini", "unknown agent gemini")):
        try:
            trial.pick_agents(named, cfg, which)
            raise AssertionError(f"{named} should stop the trial")
        except ValueError as e:
            assert message in str(e), e
    try:
        trial.pick_agents(None, cfg, lambda cli: None)
        raise AssertionError("no installed agent should stop the trial")
    except ValueError as e:
        assert "none of the agents" in str(e), e


def test_the_claude_code_reply_is_the_result_event():
    try:
        trial = _load("trial")
    except ModuleNotFoundError as e:
        print(f"skip claude test: {e}")
        return
    events = '{"type": "system"}\n{"type": "result", "result": "Welche Sprache?"}\n'
    assert trial.claude_result(events) == "Welche Sprache?"
    assert trial.claude_result("truncated") == ""


def test_the_codex_thread_id_is_read_from_the_json_events():
    try:
        trial = _load("trial")
    except ModuleNotFoundError as e:
        print(f"skip codex test: {e}")
        return
    events = '{"type": "thread.started", "thread_id": "01ab"}\nnot json\n{"type":"turn.started"}'
    assert trial.codex_thread(events) == "01ab"
    assert trial.codex_thread('{"type": "turn.started"}') is None


def test_a_vibe_turn_sets_the_model_and_stops_when_another_one_ran():
    try:
        trial = _load("trial")
    except ModuleNotFoundError as e:
        print(f"skip vibe model test: {e}")
        return
    calls, real = [], trial.sh

    def vibe(ran):
        def sh(*cmd, env=None, **kw):
            calls.append((list(map(str, cmd)), env))
            state = {"session_api": {"agent_config": {"completion": {"model": ran}}}} if ran else {}
            _write(Path(cmd[cmd.index("--output-dir") + 1]), "session/generations/1/projection-state.json", json.dumps(state))
            # what Vibe shows is the model asked for, whichever one ran
            _write(Path(cmd[cmd.index("--output-dir") + 1]), "export.json", '{"config": {"active_model": "large"}}')
            return subprocess.CompletedProcess(cmd, 0, "hello", "")
        return sh
    try:
        with tempfile.TemporaryDirectory() as tmp:
            agent = trial.Agent("vibe", {"model": "large"}, Path(tmp), Path(tmp))
            trial.sh = vibe("large")
            assert agent.send("a") == agent.send("b") == "hello"
            assert "--session-id" in calls[0][0] and "--resume" in calls[1][0], calls
            for cmd, env in calls:  # a resumed session needs it too
                assert env["VIBE_ACTIVE_MODEL"] == "large" and "PATH" in env and "--model" not in cmd, cmd
            for ran, named in (("flash", "ran flash, not large"), (None, "ran an unknown model, not large")):
                trial.sh = vibe(ran)
                try:
                    agent.send("c")
                    raise AssertionError(f"{ran} went unnoticed")
                except RuntimeError as e:
                    assert named in str(e), e
    finally:
        trial.sh = real


if __name__ == "__main__":
    test_a_vibe_turn_sets_the_model_and_stops_when_another_one_ran()
    test_placeholders_are_found_outside_frontmatter_and_code()
    test_a_use_case_whose_extensions_only_say_none_is_found()
    test_reading_a_file_counts_but_listing_it_does_not()
    test_a_shell_wrapped_listing_does_not_count_but_a_glob_read_does()
    test_the_notation_is_read_from_the_parsed_config()
    test_a_file_name_in_tool_output_or_in_the_trials_own_files_is_no_read()
    test_settings_and_chat_language()
    test_usage_counts_claude_code_cache_reads_as_input()
    test_claude_code_reads_count_and_its_globs_do_not()
    test_an_archived_source_must_keep_its_text()
    test_usage_sums_agent_and_test_human_tokens_from_the_logs()
    test_the_after_bootstrap_fixture_passes_this_revisions_lint()
    test_the_report_counts_each_cell()
    test_the_runner_counts_asking_first_only_after_an_answer_and_survives_a_failed_evaluation()
    test_the_codex_thread_id_is_read_from_the_json_events()
    test_an_agent_that_stops_without_a_question_or_a_commit_is_told_to_go_on()
    test_the_capture_test_human_knows_which_use_cases_to_create()
    test_only_installed_agents_run_unless_one_is_named()
    test_the_claude_code_reply_is_the_result_event()
    print("model trial checks: OK")
