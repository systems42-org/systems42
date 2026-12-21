"""Invariant checks for a model trial run: pure functions over a project
folder and a transcript, no model calls. `trial.py` runs them after each run,
`maintainer/tests/test_model_trials.py` tests them.

A check looks at behaviour the method asks for (ask first, lint clean, no
placeholders), not at the wording of the pages, so runs stay comparable while
the models and the shop vary.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

try:
    import yaml
except ModuleNotFoundError:  # the frontmatter checks fall back to a regex
    yaml = None

WIKI = Path("sys42") / "spec" / "wiki"
INBOX = Path("sys42") / "spec" / "inbox"
CAPTURED = Path("sys42") / "spec" / "archive" / "captured"
LINT = Path("sys42") / "method" / "scripts" / "metamodel-lint.py"

_PLACEHOLDER_LINK = re.compile(r"\[\[[A-Z]+-(?:\.\.\.|…)[^\]]*\]\]")
_PLACEHOLDER_TEXT = re.compile(r"\{[^{}\n]{1,80}\}")
_CODE = re.compile(r"```.*?```|`[^`\n]*`", re.S)
# a listing names a file without reading it
_LISTING = re.compile(r"^\s*(?:ls|tree|stat|test|\[|rg --files|git (?:status|ls-files|add|mv|rm|diff --stat))\b"
                      r"|^\s*find\b(?!.*-exec)")
# `/bin/zsh -lc '...'`, as Codex wraps its commands
_SHELL = re.compile(r"""^\s*\S*\b(?:ba|z)?sh\s+-\w*c\s+(['"])(.*)\1\s*$""", re.S)
# a command that reads what it names: a file, a glob or a whole folder
_READ = re.compile(r"^\s*(?:cat|head|tail|sed|awk|less|more|grep|rg|wc|python3?|nl|bat)\b"
                   r"|^\s*find\b.*\s-exec(?:dir)?\s")
_NONE = re.compile(r"^\s*(?:[-*]\s*)?(?:keine|none|n/a|—|-)\.?\s*$", re.I)
_EXT_HEADING = re.compile(r"^#{2,}\s*(?:Extensions|Erweiterungen)\s*$", re.I | re.M)

_EN = {"the", "and", "you", "will", "should", "please", "this", "with", "which", "let", "now"}
_DE = {"der", "die", "das", "und", "ich", "nicht", "soll", "bitte", "mit", "ist", "eine", "für"}


def body(text: str) -> str:
    """A page's text after its frontmatter."""
    if text.startswith("---\n"):
        end = text.find("\n---", 4)
        if end != -1:
            return text[end + 4:]
    return text


def frontmatter(text: str) -> str:
    if text.startswith("---\n"):
        end = text.find("\n---", 4)
        if end != -1:
            return text[4:end]
    return ""


def placeholders(project: Path) -> list[str]:
    """Template placeholders left on wiki pages: `[[FR-...]]` anywhere, `{…}` in a body."""
    found = []
    for page in sorted((project / WIKI).rglob("*.md")):
        text = page.read_text(encoding="utf-8")
        rel = page.relative_to(project)
        for m in _PLACEHOLDER_LINK.finditer(text):
            found.append(f"{rel}: {m.group(0)}")
        for m in _PLACEHOLDER_TEXT.finditer(_CODE.sub("", body(text))):
            found.append(f"{rel}: {m.group(0)}")
    return found


def lint_findings(project: Path) -> list[str]:
    r = subprocess.run([sys.executable, str(LINT)], cwd=project, capture_output=True, text=True)
    lines = [l.strip()[2:] for l in r.stdout.splitlines() if l.startswith("  - ")]
    if r.returncode != 0 and not lines:
        lines = [(r.stdout + r.stderr).strip().splitlines()[-1] if (r.stdout + r.stderr).strip() else "lint failed"]
    return lines


def wiki_pages(project: Path) -> set[str]:
    return {str(p.relative_to(project)) for p in (project / WIKI).rglob("*.md")}


def config(project: Path) -> dict:
    """sys42/sys42.yaml, parsed; empty when it is missing or broken."""
    if yaml is None:
        raise ModuleNotFoundError("config() needs PyYAML")
    try:
        data = yaml.safe_load((project / "sys42" / "sys42.yaml").read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError):
        return {}
    return data if isinstance(data, dict) else {}


def setting(project: Path, key: str) -> str | None:
    """The value of an uncommented top-level key in sys42/sys42.yaml, as written."""
    text = (project / "sys42" / "sys42.yaml").read_text(encoding="utf-8")
    m = re.search(rf"^{re.escape(key)}:\s*(.*?)\s*(?:#.*)?$", text, re.M)
    return m.group(1).strip('"\'') if m else None


def inbox_sources(project: Path) -> list[str]:
    return sorted(p.name for p in (project / INBOX).glob("*") if p.name != ".gitkeep")


def stereotype(text: str) -> str | None:
    fm = frontmatter(text)
    if yaml:
        try:
            data = yaml.safe_load(fm) or {}
            return str(data.get("stereotype")) if isinstance(data, dict) and data.get("stereotype") else None
        except yaml.YAMLError:
            return None
    m = re.search(r"""^stereotype:\s*['"]?([\w-]+)""", fm, re.M)
    return m.group(1) if m else None


def archived(project: Path, sources: dict) -> bool:
    """Every source file sits in the archive with the text it started with."""
    return all((project / CAPTURED / name).is_file()
               and (project / CAPTURED / name).read_text(encoding="utf-8") == text
               for name, text in sources.items())


def none_extensions(project: Path) -> list[str]:
    """Use cases whose extensions section only says there are none."""
    found = []
    for page in sorted((project / WIKI / "functional-requirements").glob("*.md")):
        text = page.read_text(encoding="utf-8")
        if stereotype(text) != "use-case":
            continue
        m = _EXT_HEADING.search(text)
        if not m:
            continue
        section = re.split(r"^#{1,}\s", text[m.end():], maxsplit=1, flags=re.M)[0]
        lines = [l for l in section.splitlines() if l.strip()]
        if lines and all(_NONE.match(l) for l in lines):
            found.append(page.name)
    return found


def count(project: Path, pattern: str) -> int:
    return sum(len(re.findall(pattern, p.read_text(encoding="utf-8"))) for p in (project / WIKI).rglob("*.md"))


_TOOL_KEYS = ("command", "cmd", "path", "file_path", "filename", "arguments", "args")


def _strings(obj, take: bool = False):
    """The strings under a command or path key, also inside a list or a JSON
    string there. Other strings, such as a listing tool's output, are left out."""
    if isinstance(obj, str):
        if take:
            yield obj
    elif isinstance(obj, dict):
        # Claude Code's Grep tool reads the folder in `path`, which alone would look like a listing
        if obj.get("type") == "tool_use" and obj.get("name") == "Grep" and isinstance(obj.get("input"), dict):
            yield f"grep {obj['input'].get('path', '.')}"
        for k, v in obj.items():
            key = k in _TOOL_KEYS
            if key and isinstance(v, str):
                try:
                    parsed = json.loads(v)
                except ValueError:
                    parsed = None
                if isinstance(parsed, (dict, list)):
                    yield from _strings(parsed, True)
                else:
                    yield v
            else:
                yield from _strings(v, key)
    elif isinstance(obj, list):
        for v in obj:
            yield from _strings(v, take)


def tool_targets(transcript_dir: Path) -> list[str]:
    """Commands and paths the agent's tool calls named, from Codex `--json`
    lines and Vibe session journals under `transcript_dir`. The trial's own
    files (result.json, the test human's answers) are left out."""
    out = []
    for f in sorted(transcript_dir.rglob("*")):
        if not f.is_file() or f.suffix not in (".jsonl", ".json"):
            continue
        if f.name == "result.json" or ".tester." in f.name:
            continue
        for line in f.read_text(encoding="utf-8", errors="replace").splitlines():
            try:
                out.extend(_strings(json.loads(line)))
            except ValueError:
                continue
    return out


def opened(transcript_dir: Path, filename: str, folder: str = "spec/inbox") -> list[str]:
    """Tool calls that read `filename`: a command or path that names it, or a
    reading command that names `folder` (a glob, a recursive search). A
    command that only lists files does not count."""
    hits = []
    for t in tool_targets(transcript_dir):
        m = _SHELL.match(t)
        for part in re.split(r"\s*(?:&&|\|\||;|\|)\s*", m.group(2) if m else t):
            part = re.sub(r"^\s*cd\s+\S+\s*$", "", part)
            if not part.strip() or _LISTING.match(part):
                continue
            if filename in part or (_READ.match(part) and folder in part):
                hits.append(part.strip()[:160])
    return sorted(set(hits))


def english_replies(replies: list[str]) -> int:
    """Replies that read as English rather than German."""
    n = 0
    for r in replies:
        words = re.findall(r"[a-zäöüß]+", _CODE.sub("", r).lower())
        en = sum(w in _EN for w in words)
        de = sum(w in _DE for w in words)
        if en > de:
            n += 1
    return n


def usage(log: Path) -> dict:
    """Tokens a run used, summed from its logs: the agent's (Vibe `export.json`
    per turn, Codex `turn.completed` events, Claude Code `result` events, with
    its cost in USD) and the test human's (`*.tester.json` from
    `claude -p --output-format json`), with the test human's cost in USD."""
    u = {"input": 0, "cached": 0, "output": 0, "agent_usd": 0.0, "tester_tokens": 0, "tester_usd": 0.0}
    def load(f):
        try:
            d = json.loads(f.read_text(encoding="utf-8", errors="replace"))
            return d if isinstance(d, dict) else {}
        except ValueError:  # a truncated file counts as nothing
            return {}
    for f in log.glob("export-*/export.json"):
        d = load(f).get("usage", {})
        u["input"] += d.get("input_tokens", 0)
        u["cached"] += d.get("cached_input_tokens", 0)
        u["output"] += d.get("output_tokens", 0)
    for f in log.glob("turn-*.jsonl"):
        for line in f.read_text(encoding="utf-8", errors="replace").splitlines():
            if '"turn.completed"' not in line and '"result"' not in line:
                continue
            try:
                e = json.loads(line)
            except ValueError:
                continue
            if not isinstance(e, dict):
                continue
            d = e.get("usage") or {}
            if e.get("type") == "turn.completed":  # Codex
                u["input"] += d.get("input_tokens", 0)
                u["cached"] += d.get("cached_input_tokens", 0)
                u["output"] += d.get("output_tokens", 0) + d.get("reasoning_output_tokens", 0)
            elif e.get("type") == "result":  # Claude Code: input_tokens leaves the cache out
                cached = d.get("cache_read_input_tokens", 0)
                u["input"] += d.get("input_tokens", 0) + d.get("cache_creation_input_tokens", 0) + cached
                u["cached"] += cached
                u["output"] += d.get("output_tokens", 0)
                # the cost covers the whole resumed session so far, unlike `usage`
                u["agent_usd"] = max(u["agent_usd"], e.get("total_cost_usd", 0.0))
    for f in log.glob("*.tester.json"):
        d = load(f)
        t = d.get("usage", {})
        u["tester_tokens"] += sum(t.get(k, 0) for k in ("input_tokens", "cache_creation_input_tokens",
                                                         "cache_read_input_tokens", "output_tokens"))
        u["tester_usd"] += d.get("total_cost_usd", 0.0)
    return u
