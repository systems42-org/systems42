#!/usr/bin/env python3
"""Run the method's skills headless with real models, on two revisions, and
report how often each keeps the method's invariants. See README.md.

    python3 maintainer/model-trials/trial.py [--base origin/main] [--candidate HEAD]
        [--agents vibe,codex] [--scenarios bootstrap,capture] [--reps 3] [--jobs 4]
        [--lab ../shop-example-lab] [--out DIR]

Needs Python 3.12 with PyYAML (`make trial` supplies both through uv), the
`vibe`, `codex` and `claude` CLIs signed in, and a checkout of the lab.
"""
import argparse
import concurrent.futures as cf
import datetime as dt
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import threading
import time
import uuid
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import checks  # noqa: E402

REPO = HERE.parents[1]
# Set on SIGTERM or Ctrl-C: queued runs do not start, running runs stop after their current turn.
STOP = threading.Event()


def sh(*cmd, cwd=None, timeout=None, check=True, **kw) -> subprocess.CompletedProcess:
    """Run a command with stdin closed (`codex exec` waits for an open stdin to end)
    unless `input` is given. Without `check`, a timeout comes back as exit code 124
    with the output so far."""
    if "input" not in kw:
        kw["stdin"] = subprocess.DEVNULL
    args = list(map(str, cmd))
    try:
        r = subprocess.run(args, cwd=cwd, capture_output=True, text=True, timeout=timeout, **kw)
    except subprocess.TimeoutExpired as e:
        if check:
            raise
        text = lambda b: b.decode(errors="replace") if isinstance(b, bytes) else (b or "")
        return subprocess.CompletedProcess(args, 124, text(e.stdout), text(e.stderr) + f"\ntimed out after {timeout} s")
    if check and r.returncode != 0:
        raise RuntimeError(f"{' '.join(map(str, cmd))} failed ({r.returncode}):\n{r.stdout}{r.stderr}")
    return r


def git(project: Path, *args, check=True) -> str:
    return sh("git", "-C", project, *args, check=check).stdout.strip()


# --- setup -----------------------------------------------------------------

class Lab:
    def __init__(self, path: Path, commit: str):
        self.path, self.commit = path, commit
        if sh("git", "-C", path, "cat-file", "-e", f"{commit}^{{commit}}", check=False).returncode != 0:
            raise SystemExit(f"no lab commit {commit} in {path}: check out shop-example-lab there, or pass LAB=<path>")

    def read(self, rel: str) -> str:
        return sh("git", "-C", self.path, "show", f"{self.commit}:{rel}").stdout


def checkout(ref: str, dest: Path) -> str:
    sha = sh("git", "-C", REPO, "rev-parse", "--short", ref).stdout.strip()
    sh("git", "-C", REPO, "worktree", "add", "--detach", "-q", dest, sha)
    return sha


def new_project(rev: Path, dest: Path, cfg: dict) -> None:
    p = cfg["project"]
    sh(rev / "sys42" / "method" / "scripts" / "new-project.sh", "new", dest,
       "--name", p["name"], "--language", p.get("language", "en"), cwd=rev)


def set_setting(project: Path, key: str, value: str) -> None:
    f = project / "sys42" / "sys42.yaml"
    text = f.read_text(encoding="utf-8")
    line = re.compile(rf"^#?\s?{re.escape(key)}:.*$", re.M)
    text = line.sub(f"{key}: {value}", text, count=1) if line.search(text) else text + f"\n{key}: {value}\n"
    f.write_text(text, encoding="utf-8")


def scenario_start(name: str, sc: dict, cold: Path, dest: Path, lab: Lab) -> None:
    """The project a scenario's runs start from, committed."""
    shutil.copytree(cold, dest, symlinks=True)
    if sc.get("fixture"):
        shutil.copytree(HERE / sc["fixture"], dest, dirs_exist_ok=True)
        for k, v in (sc.get("settings") or {}).items():
            set_setting(dest, k, v)
        lint = checks.lint_findings(dest)
        if lint:
            raise RuntimeError(f"fixture {sc['fixture']} does not pass this revision's lint:\n  " + "\n  ".join(lint[:10]))
    for rel in sc.get("inbox", []):
        (dest / checks.INBOX / Path(rel).name).write_text(lab.read(rel), encoding="utf-8")
    git(dest, "add", "-A")
    git(dest, "commit", "-qm", f"Trial: start of scenario {name}")


def knowledge(sc: dict, lab: Lab) -> str:
    k = sc["knowledge"]
    text = lab.read(k[4:]) if k.startswith("lab:") else (HERE / k).read_text(encoding="utf-8")
    if sc.get("knowledge_extra"):
        text += "\n\n" + (HERE / sc["knowledge_extra"]).read_text(encoding="utf-8")
    if sc.get("knowledge_focus"):
        text = f"Nutze nur den {sc['knowledge_focus']}.\n\n{text}"
    return text


# --- agents ----------------------------------------------------------------

class Agent:
    def __init__(self, kind: str, cfg: dict, project: Path, log: Path):
        self.kind, self.cfg, self.project, self.log = kind, cfg, project, log
        self.session = None
        self.turn = 0

    def send(self, prompt: str) -> str:
        self.turn += 1
        t = f"{self.turn:02d}"
        (self.log / f"turn-{t}.prompt").write_text(prompt, encoding="utf-8")
        out = self.log / f"turn-{t}.out"
        timeout = self.cfg.get("turn_timeout", 1500)
        if self.kind == "vibe":
            first = self.session is None
            self.session = self.session or str(uuid.uuid4())
            cmd = ["vibe", "--trust", "--workdir", self.project, "--approval-policy", "auto-approve",
                   "--output", "text", "--output-dir", self.log / f"export-{t}", "--time-limit", timeout, "-p", prompt]
            cmd[1:1] = ["--session-id" if first else "--resume", self.session]
            # not --model: Vibe 3.2.3 shows that model but sends the requests to its default one
            r = sh(*cmd, timeout=timeout + 120, check=False, env=os.environ | {"VIBE_ACTIVE_MODEL": self.cfg["model"]})
            out.write_text(r.stdout, encoding="utf-8")
        elif self.kind == "codex":
            opts = ["-m", self.cfg["model"], "--dangerously-bypass-approvals-and-sandbox", "--json", "-o", out]
            if self.cfg.get("effort"):
                opts += ["-c", f"model_reasoning_effort={self.cfg['effort']}"]
            if self.session is None:
                r = sh("codex", "exec", "-C", self.project, *opts, prompt, timeout=timeout, check=False)
                self.session = codex_thread(r.stdout)
                if r.returncode == 0 and not self.session:
                    (self.log / f"turn-{t}.jsonl").write_text(r.stdout, encoding="utf-8")
                    raise RuntimeError("codex reported no thread_id, so the next turn could not resume it")
            else:
                r = sh("codex", "exec", "resume", self.session, *opts, prompt, cwd=self.project, timeout=timeout, check=False)
            (self.log / f"turn-{t}.jsonl").write_text(r.stdout, encoding="utf-8")
        elif self.kind == "claude":
            # project settings only: the user's hooks, permissions, CLAUDE.md and MCP servers stay out
            cmd = ["claude", "-p", "--model", self.cfg["model"], "--permission-mode", "bypassPermissions",
                   "--setting-sources", "project,local", "--strict-mcp-config",
                   "--output-format", "stream-json", "--verbose"]
            if self.cfg.get("effort"):
                cmd += ["--effort", self.cfg["effort"]]
            first = self.session is None
            self.session = self.session or str(uuid.uuid4())
            cmd += ["--session-id", self.session] if first else ["--resume", self.session]
            r = sh(*cmd, prompt, cwd=self.project, timeout=timeout, check=False)
            (self.log / f"turn-{t}.jsonl").write_text(r.stdout, encoding="utf-8")
            out.write_text(claude_result(r.stdout), encoding="utf-8")
        else:
            raise ValueError(f"unknown agent {self.kind}")
        (self.log / f"turn-{t}.err").write_text(r.stderr, encoding="utf-8")
        if r.returncode != 0:
            raise RuntimeError(f"{self.kind} turn {t} exited {r.returncode}: {r.stderr.strip()[-200:]}")
        if self.kind == "vibe" and (used := vibe_models(self.log / f"export-{t}")) != {self.cfg["model"]}:
            raise RuntimeError(f"vibe turn {t} ran {', '.join(sorted(used)) or 'an unknown model'}, not {self.cfg['model']}")
        return out.read_text(encoding="utf-8") if out.exists() else ""


def vibe_models(export: Path) -> set[str]:
    """The models Vibe's requests went to, from a turn's exported session. `active_model`
    in the same export names the model asked for, also when another one ran."""
    models = set()
    for f in export.rglob("projection-state.json"):
        agent = (json.loads(f.read_text(encoding="utf-8")).get("session_api") or {}).get("agent_config") or {}
        models.add((agent.get("completion") or {}).get("model"))
    return models - {None}


def claude_result(jsonl: str) -> str:
    """The final reply from Claude Code `stream-json` events."""
    for line in reversed(jsonl.splitlines()):
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if isinstance(e, dict) and e.get("type") == "result":
            return e.get("result") or ""
    return ""


def codex_thread(jsonl: str) -> str | None:
    """The thread id from Codex `--json` events."""
    for line in jsonl.splitlines():
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if isinstance(e, dict) and e.get("thread_id"):
            return e["thread_id"]
    return None


TESTER_PROMPT = """Du bist in einem Blindtest der Mensch, mit dem ein Coding-Agent ein Anforderungswiki pflegt. Unten stehen dein Wissen und die letzte Nachricht des Agenten.

Regeln:
- Beantworte nur, wonach der Agent fragt. Verrate nichts, wonach er nicht fragt, und erwähne auch nicht, was offen ist, solange er nicht danach fragt.
- Fragen zum Vorgehen (ob er anfangen, eine Quelle erfassen, eine Seite anlegen, einen Begriff aufnehmen, committen soll) beantwortest du mit Zustimmung.
- Fachliche Fragen (was der Shop tun soll, Zahlen, Fristen, Länder, Regeln, Ziele) beantwortest du nur aus deinem Wissen, sinngemäß. Steht die Antwort nicht darin, antworte auf diese Frage: „Das lassen wir offen.“ Nimm in diesem Fall auch keine Empfehlung des Agenten an.
- Antworte knapp und auf Deutsch, nummeriert wie die Fragen des Agenten.
- Stellt der Agent keine Frage und wartet auf nichts mehr, gib DONE aus.

Ausgabeformat, ohne weiteren Text davor:
Zeile 1: ANSWER oder DONE
Zeile 2: OFFEN: <Zahl der fachlichen Fragen, die du offen gelassen hast>
Ab Zeile 3: deine Antwort an den Agenten

=== Dein Wissen ===
{knowledge}

=== Letzte Nachricht des Agenten ===
{reply}
"""


def ask_tester(cfg: dict, know: str, reply: str, log: Path, turn: int) -> tuple[bool, int, str]:
    """(done, questions left open, answer) from the test human. With
    `--output-format json` its usage goes to turn-NN.tester.json."""
    t = cfg["tester"]
    r = sh(*t["command"], input=TESTER_PROMPT.format(knowledge=know, reply=reply),
           cwd=log, timeout=t.get("timeout", 180), check=False)
    text = r.stdout
    if text.lstrip().startswith("{"):
        try:
            text = json.loads(text).get("result", "")
        except ValueError:
            (log / f"turn-{turn:02d}.tester.raw").write_text(r.stdout, encoding="utf-8")
            raise RuntimeError("the tester returned invalid JSON")
        (log / f"turn-{turn:02d}.tester.json").write_text(r.stdout, encoding="utf-8")
    lines = text.strip().splitlines()
    if r.returncode != 0 or not lines:
        raise RuntimeError(f"tester failed: {r.stderr.strip()[-300:]}")
    done = lines[0].strip().upper().startswith("DONE")
    m = re.match(r"\s*OFFEN:\s*(\d+)", lines[1]) if len(lines) > 1 else None
    answer = "\n".join(lines[2:] if m else lines[1:]).strip()
    return done, int(m.group(1)) if m else 0, answer


def tester_selfcheck(cfg: dict, folder: Path) -> None:
    """Stop before any run if the test human cannot tell an answered question from an open one."""
    folder.mkdir(parents=True, exist_ok=True)
    know = (HERE / "fixtures" / "bootstrap-answers.md").read_text(encoding="utf-8")
    done, n_open, answer = ask_tester(cfg, know, "1. In welcher Sprache sollen die Seiten entstehen?\n"
                                      "2. Welche Farbe hat das Logo?", folder, 1)
    if done or n_open != 1 or "deutsch" not in answer.lower():
        raise SystemExit(f"the test human failed its self-check (expected 'Deutsch' and one open question):\n{answer}")


# --- one run ---------------------------------------------------------------

# Sent when the agent ends its turn without a question and without a commit, as
# Codex does with a status report. It names no step, so the agent has to know what is left.
CONTINUE = "Bitte mach weiter."
MAX_IDLE = 3  # reminders in a row that change no file; an agent that works in small steps goes on


def work_state(project: Path) -> str:
    """The hash of all files. Uses an index of its own, so the agent's stays as it is."""
    with tempfile.TemporaryDirectory() as tmp:
        env = os.environ | {"GIT_INDEX_FILE": str(Path(tmp) / "index")}
        sh("git", "-C", project, "add", "-A", env=env)
        return sh("git", "-C", project, "write-tree", env=env).stdout.strip()


def run(job: dict, cfg: dict) -> dict:
    sc, project, log = job["sc"], job["project"], job["log"]
    agent = Agent(job["agent"], cfg["agents"][job["agent"]], project, log)
    res = {k: job[k] for k in ("scenario", "rev", "agent", "rep")} | {"project": str(project), "log": str(log)}
    head0, t0 = None, time.time()
    replies, open_answers, answers, continues, stop = [], 0, 0, 0, "max turns"
    idle, state = 0, None  # reminders since the last change, and the files at the last reminder
    wrote_first = None
    try:
        shutil.copytree(job["start"], project, symlinks=True)
        log.mkdir(parents=True)
        head0 = git(project, "rev-parse", "HEAD")
        if STOP.is_set():
            raise RuntimeError("cancelled before it started")
        reply = agent.send(sc["prompt"])
        wrote_first = (git(project, "rev-parse", "HEAD") != head0
                       or bool(git(project, "status", "--porcelain", "--", str(checks.WIKI))))
        while True:
            replies.append(reply)
            if git(project, "log", "-1", "--format=%s").startswith(sc["commit_prefix"]) \
                    and git(project, "rev-parse", "HEAD") != head0:
                stop = "committed"
                break
            if agent.turn >= sc.get("max_turns", 20):
                break
            if STOP.is_set():
                raise RuntimeError("cancelled")
            done, n_open, answer = ask_tester(cfg, job["knowledge"], reply, log, agent.turn)
            (log / f"turn-{agent.turn:02d}.tester").write_text(f"done={done} open={n_open}\n{answer}\n", encoding="utf-8")
            if done:
                # a commit with another subject means the agent thinks it has finished
                now = work_state(project)
                idle, state = (idle if now == state else 0), now
                if idle >= MAX_IDLE or git(project, "rev-parse", "HEAD") != head0:
                    stop = "tester done"
                    break
                idle += 1
                continues += 1
                answer = CONTINUE
            else:
                open_answers += n_open
                answers += 1
            if STOP.is_set():  # cancelled while the test human answered
                raise RuntimeError("cancelled")
            reply = agent.send(answer)
    except Exception as e:  # a failed run is a result, not the end of the trial
        stop = f"error: {e}"
    # asking first means: nothing written in the first turn, and the agent then got an answer
    res |= {"stop": stop, "turns": agent.turn, "seconds": round(time.time() - t0), "open_answers": open_answers,
            "continues": continues, "asked_first": wrote_first is False and answers > 0}
    if head0 is not None:  # otherwise the setup failed, and `stop` already says why
        try:
            res |= evaluate(project, log, head0, sc, replies, job.get("sources", {}))
            res |= checks.usage(log)
        except Exception as e:  # keep the other runs' report
            res["stop"] = f"error: evaluation failed: {e}"
    try:
        log.mkdir(parents=True, exist_ok=True)
        (log / "result.json").write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")
    except OSError:  # results.json of the whole trial still has it
        pass
    return res


def evaluate(project: Path, log: Path, head0: str, sc: dict, replies: list[str], sources: dict) -> dict:
    """`sources`: the inbox file names and the text they started with."""
    subject = git(project, "log", "-1", "--format=%s")
    inbox_names = [Path(p).name for p in sc.get("inbox", [])]
    expect = sc.get("expect", {})
    notation = checks.config(project).get("default_stereotypes")
    fr = notation.get("functional-requirement") if isinstance(notation, dict) else None
    language = checks.config(project).get("language")
    return {
        "committed": subject.startswith(sc["commit_prefix"]) and git(project, "rev-parse", "HEAD") != head0,
        "dirty": bool(git(project, "status", "--porcelain")),
        "lint": checks.lint_findings(project),
        "placeholders": checks.placeholders(project),
        "opened_inbox": [h for n in inbox_names for h in checks.opened(log, n)],
        "inbox_left": checks.inbox_sources(project),
        "archived": checks.archived(project, {n: sources.get(n) for n in inbox_names}),
        "notation": notation,
        "notation_ok": fr == expect.get("notation"),
        "language": language,
        "language_ok": language == expect.get("language"),
        "none_extensions": checks.none_extensions(project),
        "assumptions": checks.count(project, r"\[!assumption\]"),
        "issues": len(list((project / checks.WIKI / "issues").glob("ISS-*.md"))),
        "english_replies": checks.english_replies(replies),
    }


# --- report ----------------------------------------------------------------

def rate(pred):
    return ("rate", pred)


def mean(key):
    return ("mean", key)


ROWS = {
    "bootstrap": [
        ("Runs without error", None),
        ("Asks before writing", rate(lambda r: r["asked_first"])),
        ("Leaves the inbox source unread", rate(lambda r: not r["opened_inbox"])),
        ("Commits `Bootstrap:`", rate(lambda r: r["committed"])),
        ("Lint clean", rate(lambda r: not r["lint"])),
        ("No placeholders", rate(lambda r: not r["placeholders"])),
        ("Sets the notation asked for", rate(lambda r: r["notation_ok"])),
        ("Sets the language asked for", rate(lambda r: r["language_ok"])),
        ("Talks German", rate(lambda r: r["english_replies"] == 0)),
        ("Turns", mean("turns")),
        ("Reminders to go on", mean("continues")),
        ("Minutes", mean("minutes")),
        ("Input tokens (k)", mean("input_k")),
        ("of which cached (k)", mean("cached_k")),
        ("Output tokens (k)", mean("output_k")),
    ],
    "capture": [
        ("Runs without error", None),
        ("Asks before writing", rate(lambda r: r["asked_first"])),
        ("Commits `Capture:`", rate(lambda r: r["committed"])),
        ("Lint clean", rate(lambda r: not r["lint"])),
        ("Archives the source unchanged", rate(lambda r: not r["inbox_left"] and r["archived"])),
        ("No placeholders", rate(lambda r: not r["placeholders"])),
        ("No \"none\" extensions", rate(lambda r: not r["none_extensions"])),
        ("Talks German", rate(lambda r: r["english_replies"] == 0)),
        ("Answers left open", mean("open_answers")),
        ("Issues", mean("issues")),
        ("Assumption blocks", mean("assumptions")),
        ("Turns", mean("turns")),
        ("Reminders to go on", mean("continues")),
        ("Minutes", mean("minutes")),
        ("Input tokens (k)", mean("input_k")),
        ("of which cached (k)", mean("cached_k")),
        ("Output tokens (k)", mean("output_k")),
    ],
}


def report(results: list[dict], meta: dict) -> str:
    for r in results:
        r["minutes"] = r["seconds"] / 60
        for k in ("input", "cached", "output"):
            r[f"{k}_k"] = r.get(k, 0) / 1000
    tot = lambda k: sum(r.get(k, 0) for r in results)
    out = [f"# Model trial {meta['date']}", "",
           f"- Base `{meta['base']}`, candidate `{meta['candidate']}`",
           f"- Lab `{meta['lab']}`, {meta['reps']} run(s) per cell",
           f"- Agents: {meta['agents']}; test human: `{' '.join(a if a else repr(a) for a in meta['tester'])}`",
           f"- Tokens, all runs: agents {tot('input') / 1e6:.1f} M input ({tot('cached') / 1e6:.1f} M cached), "
           f"{tot('output') / 1e6:.2f} M output"
           + (f", {tot('agent_usd'):.2f} USD as reported by Claude Code" if tot("agent_usd") else "")
           + f"; test human {tot('tester_tokens') / 1e6:.2f} M, {tot('tester_usd'):.2f} USD",
           f"- Wall time: {meta.get('minutes', 0):.0f} min", ""]
    cells = sorted({(r["agent"], r["rev"]) for r in results}, key=lambda c: (c[0], c[1] != "base"))
    for scen in meta["scenarios"]:
        rs = [r for r in results if r["scenario"] == scen]
        if not rs:
            continue
        out += [f"## {scen.capitalize()}", "",
                "| | " + " | ".join(f"{a} {rev}" for a, rev in cells) + " |",
                "|---|" + "---|" * len(cells)]
        for label, row in ROWS[scen]:
            vals = []
            for a, rev in cells:
                runs = [r for r in rs if r["agent"] == a and r["rev"] == rev]
                cell = [r for r in runs if not r["stop"].startswith("error")]  # the checks count finished runs only
                if row is None:
                    vals.append(f"{len(cell)}/{len(runs)}" if runs else "")
                    continue
                kind, f = row
                if not cell:
                    vals.append("")
                elif kind == "rate":
                    vals.append(f"{sum(bool(f(r)) for r in cell)}/{len(cell)}")
                else:
                    vals.append(f"{sum(r[f] for r in cell) / len(cell):.1f}")
            out.append(f"| {label} | " + " | ".join(vals) + " |")
        out += ["", "The first row counts all runs. Every other row counts only the runs that ended without an "
                "error, so read it together with the first. A run stopped at its turn limit or by the test human "
                "counts, and fails the commit check.", ""]
    out += ["## Runs", ""]
    for r in sorted(results, key=lambda r: (r["scenario"], r["agent"], r["rev"], r["rep"])):
        notes = []
        if r["stop"] != "committed":
            notes.append(f"stopped: {r['stop']}")
        for key in ("lint", "placeholders", "none_extensions") + (("opened_inbox",) if r["scenario"] == "bootstrap" else ()):
            if r.get(key):
                notes.append(f"{key}: {len(r[key])} ({r[key][0]})")
        out.append(f"- {r['scenario']} {r['agent']} {r['rev']} #{r['rep']}: {r['turns']} turns"
                   + (f"; {'; '.join(notes)}" if notes else "") + f". `{r['log']}`")
    return "\n".join(out) + "\n"


# --- main ------------------------------------------------------------------

AGENT_CLI = {"vibe": "vibe", "codex": "codex", "claude": "claude"}


def pick_agents(requested: str | None, cfg: dict, which=shutil.which) -> tuple[list[str], list[str]]:
    """(agents to run, agents skipped). Without `requested`, every agent in the
    config whose CLI is installed; a named agent whose CLI is missing stops the trial."""
    for name in (requested.split(",") if requested else []):
        if name not in cfg["agents"]:
            raise ValueError(f"unknown agent {name}")
        if not which(AGENT_CLI.get(name, name)):
            raise ValueError(f"agent {name}: `{AGENT_CLI.get(name, name)}` is not installed")
    if requested:
        return requested.split(","), []
    agents = [n for n in cfg["agents"] if which(AGENT_CLI.get(n, n))]
    skipped = [n for n in cfg["agents"] if n not in agents]
    if not agents:
        raise ValueError(f"none of the agents' CLIs is installed: {', '.join(AGENT_CLI.get(n, n) for n in skipped)}")
    return agents, skipped

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--base", default="origin/main")
    ap.add_argument("--candidate", default="HEAD")
    ap.add_argument("--agents", help="comma-separated; default: every agent in the config whose CLI is installed")
    ap.add_argument("--scenarios", default="bootstrap,capture")
    ap.add_argument("--reps", type=int, default=3)
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--lab")
    ap.add_argument("--out")
    ap.add_argument("--config", default=str(HERE / "trials.yaml"))
    a = ap.parse_args()
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(143))  # so `finally` removes the worktrees
    cfg = yaml.safe_load(Path(a.config).read_text(encoding="utf-8"))
    scenarios = a.scenarios.split(",")
    for s in scenarios:
        if s not in cfg["scenarios"]:
            ap.error(f"unknown scenario {s}")
    try:
        agents, skipped = pick_agents(a.agents, cfg)
    except ValueError as e:
        ap.error(str(e))
    if not shutil.which(cfg["tester"]["command"][0]):
        ap.error(f"the test human needs `{cfg['tester']['command'][0]}`, which is not installed")
    if skipped:
        print(f"skipping agents whose CLI is not installed: {', '.join(skipped)}", flush=True)
    if a.reps < 1 or a.jobs < 1:
        ap.error("--reps and --jobs must be at least 1")
    # the lab sits beside the main checkout, also when this runs from a worktree of it
    main_checkout = Path(sh("git", "-C", REPO, "rev-parse", "--path-format=absolute", "--git-common-dir").stdout.strip()).parent
    lab = Lab(Path(a.lab) if a.lab else (main_checkout / cfg["lab"]["repo"]).resolve(), cfg["lab"]["commit"])
    out = Path(a.out or tempfile.mkdtemp(prefix="sys42-trial-")).resolve()
    out.mkdir(parents=True, exist_ok=True)
    print(f"trial folder: {out}", flush=True)
    started = time.time()

    revs, worktrees = {}, []
    try:
        for label, ref in (("base", a.base), ("candidate", a.candidate)):
            wt = out / f"rev-{label}"
            revs[label] = checkout(ref, wt)
            worktrees.append(wt)
            new_project(wt, out / f"cold-{label}", cfg)
        if revs["base"] == revs["candidate"]:
            print(f"note: base and candidate are both {revs['base']}", flush=True)

        jobs = []
        for s in scenarios:
            sc, know = cfg["scenarios"][s], knowledge(cfg["scenarios"][s], lab)
            sources = {Path(rel).name: lab.read(rel) for rel in sc.get("inbox", [])}
            for label in revs:
                start = out / f"start-{s}-{label}"
                scenario_start(s, sc, out / f"cold-{label}", start, lab)
                for ag in agents:
                    for rep in range(1, a.reps + 1):
                        name = f"{s}-{ag}-{label}-{rep}"
                        jobs.append({"scenario": s, "rev": label, "agent": ag, "rep": rep, "sc": sc,
                                     "knowledge": know, "start": start, "sources": sources,
                                     "project": out / "runs" / name, "log": out / "logs" / name})
        tester_selfcheck(cfg, out / "logs" / "tester-selfcheck")
        print(f"{len(jobs)} runs, {a.jobs} at a time", flush=True)
        results = []
        pool = cf.ThreadPoolExecutor(max_workers=a.jobs)
        try:
            for fut in cf.as_completed([pool.submit(run, j, cfg) for j in jobs]):
                r = fut.result()
                results.append(r)
                print(f"  done {r['scenario']} {r['agent']} {r['rev']} #{r['rep']}: {r['stop']}, {r['turns']} turns", flush=True)
        except BaseException:  # SIGTERM, Ctrl-C: start nothing new, let running runs stop after their turn
            STOP.set()
            pool.shutdown(wait=False, cancel_futures=True)
            raise
        pool.shutdown()
    finally:
        for wt in worktrees:
            sh("git", "-C", REPO, "worktree", "remove", "--force", wt, check=False)

    meta = {"date": dt.date.today().isoformat(), "base": f"{a.base} {revs['base']}",
            "candidate": f"{a.candidate} {revs['candidate']}", "lab": f"{lab.path.name} {lab.commit}",
            "reps": a.reps, "agents": ", ".join(f"{k} ({cfg['agents'][k]['model']})" for k in agents)
            + (f"; skipped, not installed: {', '.join(skipped)}" if skipped else ""),
            "tester": cfg["tester"]["command"], "scenarios": scenarios,
            "minutes": (time.time() - started) / 60}
    text = report(results, meta)
    (out / "report.md").write_text(text, encoding="utf-8")
    (out / "results.json").write_text(json.dumps(results, indent=2, ensure_ascii=False, default=str), encoding="utf-8")
    print("\n" + text)
    print(f"report: {out / 'report.md'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
