#!/usr/bin/env python3
"""Verify a published Starter Kit release end to end (Python 3.12+, stdlib only).

Default run: downloads the release assets of GitHub systems42-org/systems42,
checks them, and runs every installation route in throwaway folders. It
calls no AI agent and costs nothing.

Agent sessions cost money (tokens). They run only on an explicit request:
--claude, --codex, --agy, --vibe and/or --opencode, after a warning you confirm by typing yes.
OpenCode uses its default model unless you pass --opencode-model provider/model.
Headless agy auto-denies shell commands, so its Bootstrap run is usually INCONCLUSIVE.

    python maintainer/verify-release.py --release v0.1.0-rc.2
    python maintainer/verify-release.py --release v0.1.0 --from v0.1.0-rc.3
    python maintainer/verify-release.py --release v0.1.0 --assets dist --from v0.1.0-rc.3
    python maintainer/verify-release.py --release v0.1.0-rc.2 --claude
    py -3 maintainer\\verify-release.py --release v0.1.0-rc.2 --claude --codex
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
import platform
import re
import shutil
import stat
import subprocess
import sys
import tempfile
from urllib.request import Request, urlopen
import zipfile

REPO = "systems42-org/systems42"
ASSETS = ("install.py", "SHA256SUMS", "systems42-starter-kit.zip", "sys42-install.zip")
SKILLS = ("sys42-bootstrap", "sys42-capture", "sys42-implement", "sys42-inspect",
          "sys42-new-project", "sys42-recover", "sys42-report", "sys42-resolve")
TOP_LEVEL = {".agents", ".claude", ".gitignore", "AGENTS.md", "CLAUDE.md", "sys42"}
RESULTS: list[tuple[str, str, str]] = []

BOOTSTRAP_PROMPT = (
    "Run the bootstrap workflow (sys42-bootstrap) in this repository. This is an "
    "automated test and no human is available, so take the following as the human's "
    "answers and approval, and do not ask questions. System name: Foo-Shop. Tagline: "
    "A test shop. Project language: en. Vision: for testers who need a quick check, "
    "Foo-Shop is a demo that proves the install works. First domain term the team "
    "disagreed about: Warenkorb versus Einkaufswagen. First stakeholder: Tester. "
    "Write the pages."
)


def record(status, name, detail=""):
    RESULTS.append((status, name, detail))
    print(f"  {status:<12} {name}" + (f"  [{detail}]" if detail else ""), flush=True)


def check(name, ok, detail=""):
    record("PASS" if ok else "FAIL", name, "" if ok else detail)
    return ok


def stage(title):
    print(f"\n== {title}", flush=True)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def run(cmd, cwd=None, timeout=300):
    try:
        return subprocess.run([str(c) for c in cmd], cwd=cwd, capture_output=True, text=True,
                              encoding="utf-8", errors="replace", timeout=timeout,
                              stdin=subprocess.DEVNULL)
    except subprocess.TimeoutExpired as exc:
        return subprocess.CompletedProcess(cmd, 124, "", f"timeout after {timeout}s: {exc}")


def out(result):
    return (result.stdout or "") + (result.stderr or "")


def git_init(path):
    path.mkdir(parents=True, exist_ok=True)
    result = run(["git", "init", "-q"], cwd=path)
    if result.returncode:
        raise RuntimeError(f"git init failed in {path}: {out(result)}")


def porcelain(path):
    result = run(["git", "status", "--porcelain"], cwd=path)
    if result.returncode:
        raise RuntimeError(f"git status failed in {path}: {out(result)}")
    return result.stdout


def tree(path):
    """Every file below path except .git, with its hash. Detects any write."""
    return {p.relative_to(path).as_posix(): sha(p.read_bytes())
            for p in sorted(path.rglob("*"))
            if p.is_file() and ".git" not in p.relative_to(path).parts}


def is_link(path):
    return path.is_symlink() or path.is_junction()


def remove_tree(path):
    def retry(func, name, _exc):  # Git's object files are read-only on Windows
        os.chmod(name, stat.S_IWRITE)
        func(name)
    shutil.rmtree(path, onexc=retry)


def download(tag, name):
    url = f"https://github.com/{REPO}/releases/download/{tag}/{name}"
    with urlopen(Request(url, headers={"User-Agent": "Systems42 release verification"}),
                 timeout=60) as reply:
        return reply.read()


def kit_files(target):
    """Return {path: sha256} of the Systems42-owned files, read from the manifest."""
    manifest = json.loads((target / "sys42/method/install-manifest.json").read_text(encoding="utf-8"))
    return manifest, {n: e["sha256"] for n, e in manifest["files"].items() if e["owner"] == "systems42"}


def verify_kit(label, target, tag, extra_untracked=()):
    try:
        manifest, owned = kit_files(target)
    except (OSError, ValueError, KeyError) as exc:
        return check(f"{label}: manifest readable", False, str(exc))
    ok = check(f"{label}: manifest names {tag}", manifest.get("release") == tag, str(manifest.get("release")))
    bad = [n for n, h in owned.items()
           if not (target / n).is_file() or sha((target / n).read_bytes()) != h]
    essential = ["sys42/method/AGENTS.md", "sys42/dashboard.sh",
                 *(f"{folder}/{s}/SKILL.md" for s in SKILLS for folder in (".agents/skills", ".claude/skills"))]
    absent = [n for n in essential if n not in owned]
    ok &= check(f"{label}: all {len(owned)} Systems42 files match their hashes",
                bool(owned) and not bad and not absent, ", ".join((bad + absent)[:3]) or "empty inventory")
    problems = []
    for name in SKILLS:
        for folder in (".agents/skills", ".claude/skills"):
            skill = target / folder / name / "SKILL.md"
            if not skill.is_file() or is_link(skill) or is_link(skill.parent):
                problems.append(f"{folder}/{name}")
    ok &= check(f"{label}: all {len(SKILLS)} skills are real files in .agents and .claude, no links",
                not problems, ", ".join(problems[:3]))
    yaml_text = (target / "sys42/sys42.yaml").read_text(encoding="utf-8")
    pin = manifest.get("dashboard", {}).get("version", "?")
    ok &= check(f"{label}: sys42.yaml pins dashboard {pin}",
                re.search(rf'^dashboard_version:\s*"?{re.escape(pin)}"?\s*$', yaml_text, re.M) is not None,
                yaml_text[:80])
    ok &= check(f"{label}: launcher present", (target / "sys42/dashboard.sh").is_file())
    extra = {line[3:].split("/")[0].rstrip() for line in porcelain(target).splitlines()} - TOP_LEVEL - set(extra_untracked)
    ok &= check(f"{label}: Git sees only the expected new top-level entries", not extra, ", ".join(sorted(extra)))
    return ok


def installer(assets, *args, cwd=None):
    return run([sys.executable, assets / "install.py", "install", *args], cwd=cwd)


def stage_assets(tag, work, local=None):
    stage("Release assets" + (f" from {local}" if local else ""))
    assets = work / "assets"
    assets.mkdir()
    for name in ASSETS:
        try:
            data = (local / name).read_bytes() if local else download(tag, name)
        except Exception as exc:  # noqa: BLE001 - any download problem is a finding
            check(f"{'read' if local else 'download'} {name}", False, str(exc))
            return None
        (assets / name).write_bytes(data)
        check(f"{'read' if local else 'download'} {name}", len(data) > 0, "empty")
    sums = {}
    for line in (assets / "SHA256SUMS").read_text(encoding="ascii").splitlines():
        match = re.fullmatch(r"([0-9a-f]{64})  ([A-Za-z0-9._-]+)", line)
        if match:
            sums[match[2]] = match[1]
    matched = [check(f"SHA256SUMS matches {name}", sums.get(name) == sha((assets / name).read_bytes()))
               for name in ("install.py", "systems42-starter-kit.zip")]
    if not all(matched):
        record("FAIL", "stopped: a downloaded file does not match SHA256SUMS, nothing is executed")
        return None
    if "sys42-install.zip" in sums:
        check("SHA256SUMS matches sys42-install.zip",
              sums["sys42-install.zip"] == sha((assets / "sys42-install.zip").read_bytes()))
    else:
        record("NOTE", "sys42-install.zip is not listed in SHA256SUMS (releases before v0.1.0-rc.3)",
               "listed: " + ", ".join(sorted(sums)))
    return assets


def stage_update(previous, tag, work, assets):
    """Update from the preceding release to this one, in separate repositories (FR-064)."""
    stage(f"Update from {previous} to {tag}")
    kit = assets / "systems42-starter-kit.zip"

    def from_previous(name):
        t = work / name
        git_init(t)
        r = installer(assets, "--release", previous, "--target", t)
        if not check(f"{name}: {previous} installed", r.returncode == 0, out(r)[-300:]):
            return None
        return t

    def commit_all(t, message):
        """Commit the test project, as a migrating update needs a clean working tree."""
        for key, value in (("user.name", "Release check"), ("user.email", "release-check@example.test")):
            run(["git", "config", key, value], cwd=t)
        run(["git", "add", "-A"], cwd=t)
        r = run(["git", "commit", "-q", "-m", message], cwd=t)
        check(f"test project committed: {message}", r.returncode == 0, out(r)[-200:])

    def metamodel(text):
        match = re.search(r'^version:\s*"?([0-9.]+)"?', text, re.M)
        return match[1] if match else None

    with zipfile.ZipFile(kit) as archive:
        target_version = metamodel(archive.read("sys42/method/metamodel/metamodel-version.md").decode("utf-8"))

    def update(t, zip_path, *extra):
        return run([sys.executable, assets / "install.py", "update", "--zip", zip_path, "--target", t, *extra])

    t = from_previous("update keeps project work")
    if t:
        config = t / "sys42/sys42.yaml"
        text = config.read_text(encoding="utf-8")
        text = re.sub(r"^system_name:.*$", 'system_name: "Foo-Shop"', text, count=1, flags=re.M)
        text = re.sub(r"^dashboard_version:.*$", 'dashboard_version: "0.0.1"  # local override', text,
                      count=1, flags=re.M)
        config.write_text(text, encoding="utf-8", newline="\n")
        work_files = {
            "sys42/spec/wiki/goals/GOAL-001-foo-shop.md": "# Foo-Shop\n",
            "sys42/custom/templates/our-template.md": "# Ours\n",
            "README.md": "Our project\n",
        }
        for name, body in work_files.items():
            (t / name).parent.mkdir(parents=True, exist_ok=True)
            (t / name).write_text(body, encoding="utf-8", newline="\n")
        commit_all(t, "Project work")
        installed_version = metamodel((t / "sys42/method/metamodel/metamodel-version.md").read_text(encoding="utf-8"))
        r = update(t, kit)
        check("update to the candidate succeeds", r.returncode == 0, out(r)[-300:])
        if installed_version != target_version:
            version_now = metamodel((t / "sys42/method/metamodel/metamodel-version.md").read_text(encoding="utf-8"))
            check(f"metamodel moved from {installed_version} to {target_version}",
                  version_now == target_version, str(version_now))
            check("update reports the migration steps it ran",
                  f"to {target_version}." in out(r) and "Migrated metamodel" in out(r), out(r)[-300:])
        check("project files are unchanged",
              config.read_text(encoding="utf-8") == text
              and all((t / n).read_text(encoding="utf-8") == b for n, b in work_files.items()))
        check("the dashboard override is kept and reported", "Kept your dashboard_version 0.0.1" in out(r),
              out(r)[-300:])
        manifest, owned = kit_files(t)
        check(f"manifest names {tag}", manifest.get("release") == tag, str(manifest.get("release")))
        bad = [n for n, h in owned.items() if not (t / n).is_file() or sha((t / n).read_bytes()) != h]
        check(f"all {len(owned)} Systems42 files match the candidate", bool(owned) and not bad, ", ".join(bad[:3]))
        before = tree(t)
        r = update(t, kit)
        check("a second update has nothing to do", r.returncode == 0 and "nothing to update" in out(r)
              and tree(t) == before, out(r)[-300:])

    t = from_previous("update stops on a conflict")
    if t:
        old = kit_files(t)[1]
        with zipfile.ZipFile(kit) as archive:
            new = {n: e for n, e in json.loads(archive.read("sys42/method/install-manifest.json"))["files"].items()
                   if e["owner"] == "systems42"}
        changed = sorted(n for n in old.keys() & new.keys() if old[n] != new[n]["sha256"] and n.endswith(".md"))
        target_kit = kit
        if not changed:
            record("NOTE", "no Markdown file differs between the releases; using a fixture with one change")
            spec = importlib.util.spec_from_file_location("candidate_installer", assets / "install.py")
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            files = module.read_kit(kit.read_bytes())
            manifest = json.loads(files[module.MANIFEST][0])
            name = "sys42/method/AGENTS.md"
            body = files[name][0] + b"\nChanged by the update check.\n"
            files[name] = (body, files[name][1])
            manifest["files"][name]["sha256"] = module.sha(body)
            files[module.MANIFEST] = (module.json_bytes(manifest), 0o644)
            target_kit = work / "fixture kit.zip"
            target_kit.write_bytes(module.make_zip(files))
            changed = [name]
        edited = t / changed[0]
        edited.write_bytes(edited.read_bytes() + b"\nA local edit.\n")
        commit_all(t, "A local edit")
        before = tree(t)
        r = update(t, target_kit)
        check(f"update reports the conflict in {changed[0]}",
              r.returncode != 0 and f"conflict: {changed[0]}" in out(r), out(r)[-300:])
        check("nothing was written", tree(t) == before)


def stage_routes(tag, work, assets):
    routes = {}
    stage("Route: terminal (install.py --release), path with a space")
    t = work / "route terminal"
    git_init(t)
    r = installer(assets, "--release", tag, "--target", t)
    if check("exit code 0", r.returncode == 0, out(r)[-300:]):
        verify_kit("terminal", t, tag)
        routes["terminal"] = t

    stage("Route: ZIP (extract, git init)")
    t = work / "route zip"
    t.mkdir()
    with zipfile.ZipFile(assets / "systems42-starter-kit.zip") as archive:
        archive.extractall(t)
    git_init(t)
    if (t / "sys42/method/install-manifest.json").is_file():
        verify_kit("zip", t, tag)
        routes["zip"] = t
    else:
        check("ZIP holds a manifest", False)

    stage("Route: setup skill (install_release.py, downloads and checks checksums)")
    t = work / "route skill"
    git_init(t)
    with zipfile.ZipFile(assets / "sys42-install.zip") as archive:
        archive.extractall(t / ".claude/skills")
    helper = t / ".claude/skills/sys42-install/install_release.py"
    check("skill folder holds SKILL.md and install_release.py",
          helper.is_file() and (helper.parent / "SKILL.md").is_file())
    r = run([sys.executable, helper, "--target", t, "--release", tag])
    if check("exit code 0", r.returncode == 0, out(r)[-300:]):
        verify_kit("skill", t, tag, extra_untracked=())
        routes["skill"] = t

    stage("Route: --init into a new folder")
    t = work / "route init"
    r = installer(assets, "--release", tag, "--target", t, "--init")
    if check("exit code 0", r.returncode == 0, out(r)[-300:]):
        check("Git repository created", (t / ".git").is_dir())
        if verify_kit("init", t, tag):
            routes["init"] = t

    stage("Routes agree")
    owned = {}
    for name, path in routes.items():
        owned[name] = kit_files(path)[1]
    if len(owned) > 1:
        first = next(iter(owned.values()))
        check("every route installs the same Systems42 files, hashes included",
              all(v == first for v in owned.values()),
              ", ".join(f"{n}={len(v)}" for n, v in owned.items()))
    return routes


def stage_rerun_and_conflict(tag, assets, routes):
    target = routes.get("terminal")
    if not target:
        record("SKIP", "re-run and conflict", "terminal route failed")
        return
    stage("Second run is a no-op, a changed kit file is a conflict")
    before = tree(target)
    r = installer(assets, "--release", tag, "--target", target)
    check("second run succeeds", r.returncode == 0, out(r)[-300:])
    check("second run changes no file (names and hashes)", tree(target) == before)
    yaml = target / "sys42/sys42.yaml"
    original = yaml.read_bytes()
    yaml.write_bytes(original + b"# local change\n")
    before = tree(target)
    r = installer(assets, "--release", tag, "--target", target)
    check("changed file stops the run with 'Installation conflict: sys42/sys42.yaml'",
          r.returncode != 0 and "Installation conflict: sys42/sys42.yaml" in out(r), out(r)[-300:])
    check("the conflict writes nothing", tree(target) == before)
    yaml.write_bytes(original)


def stage_existing_repository(work, assets):
    stage("Existing repository keeps its own AGENTS.md and CLAUDE.md")
    t = work / "existing"
    git_init(t)
    (t / "AGENTS.md").write_bytes(b"# Mine\n\nOwn rules.\n")
    (t / "CLAUDE.md").write_bytes(b"Own Claude note\n")
    r = installer(assets, "--zip", assets / "systems42-starter-kit.zip", "--target", t)
    agents = (t / "AGENTS.md").read_bytes()
    check("exit code 0", r.returncode == 0, out(r)[-300:])
    check("AGENTS.md keeps the project's text and gets one managed block",
          agents.startswith(b"# Mine\n\nOwn rules.\n") and agents.count(b"<!-- sys42:begin") == 1)
    check("CLAUDE.md is untouched", (t / "CLAUDE.md").read_bytes() == b"Own Claude note\n")
    check("the installer says to import AGENTS.md", "@AGENTS.md" in out(r))


def stage_target_guards(tag, work, assets):
    stage("Target guards")
    parent = work / "guards"
    git_init(parent / "proj one")
    plain = parent / "plain"
    plain.mkdir()
    for route, extra in (("--release", [tag]), ("--zip", [assets / "systems42-starter-kit.zip"])):
        r = installer(assets, route, *extra, "--target", parent / "proj")
        check(f"truncated path is refused ({route})",
              r.returncode != 0 and "Ambiguous target" in out(r) and not (parent / "proj").exists(),
              out(r)[-300:])
    r = installer(assets, "--zip", assets / "systems42-starter-kit.zip", "--target", plain)
    check("a folder without Git says to run git init or use --init",
          r.returncode != 0 and "is not a Git repository" in out(r) and "returned non-zero" not in out(r),
          out(r)[-300:])
    check("nothing was written there", tree(plain) == {})


def tampered_zip(path):
    source = zipfile.ZipFile(path)
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as target:
        for entry in source.infolist():
            data = source.read(entry.filename)
            if entry.filename == "sys42/method/AGENTS.md":
                data += b"\ntampered\n"
            target.writestr(entry, data)
    return buffer.getvalue()


def stage_tampering(tag, work, assets):
    stage("Tampering and missing releases write nothing")
    bad = work / "tampered.zip"
    bad.write_bytes(tampered_zip(assets / "systems42-starter-kit.zip"))
    t = work / "tamper installer"
    git_init(t)
    r = installer(assets, "--zip", bad, "--target", t)
    check("installer rejects a ZIP that differs from its manifest",
          r.returncode != 0 and "checksum" in out(r).lower(), out(r)[-300:])
    check("nothing was written", tree(t) == {})

    helper_path = work / "route skill/.claude/skills/sys42-install/install_release.py"
    if helper_path.is_file():
        spec = importlib.util.spec_from_file_location("install_release", helper_path)
        helper = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(helper)
        t = work / "tamper skill"
        git_init(t)

        def fetch(url):
            name = url.rsplit("/", 1)[1]
            data = (assets / name).read_bytes()
            return bad.read_bytes() if name == "systems42-starter-kit.zip" else data
        try:
            helper.install(t, tag, fetch)
            check("setup skill rejects a download that differs from SHA256SUMS", False, "no error")
        except ValueError as exc:
            check("setup skill rejects a download that differs from SHA256SUMS",
                  "checksum" in str(exc).lower(), str(exc))
        check("nothing was written", tree(t) == {})

        t = work / "missing release"
        git_init(t)
        r = run([sys.executable, helper_path, "--target", t, "--release", "v0.0.0-does-not-exist"])
        check("a missing release gives a readable message, not a traceback",
              r.returncode != 0 and "Could not find" in out(r) and "Traceback" not in out(r), out(r)[-300:])
        check("nothing was written", tree(t) == {})


def agent_warning(names):
    print("\n" + "!" * 72)
    print("WARNING: the following agent sessions cost money (tokens) and take minutes:")
    for name in names:
        print(f"  - {name}")
    print("They run headless in throwaway folders. The agents may run Python and Git")
    print("commands; that is not a sandbox. Use a release and a machine you trust.")
    print("!" * 72)


def stage_claude(tag, work, assets, args):
    exe = shutil.which("claude")
    stage("Agent session: Claude Code installs through the setup skill")
    if not exe:
        record("INCONCLUSIVE", "claude not found on PATH")
        return None
    tools = "Read,Glob,Grep,Bash(python:*),Bash(python3:*),Bash(py:*),Bash(git:*)"
    base = [exe, "--permission-mode", "acceptEdits", "--allowedTools", tools]
    if args.claude_model:
        base += ["--model", args.claude_model]
    t = work / "agent claude"
    git_init(t)
    with zipfile.ZipFile(assets / "sys42-install.zip") as archive:
        archive.extractall(t / ".claude/skills")
    prompt = (f"Use the sys42-install skill to install Systems42 release {tag} into {t}. "
              "The target is final and no human is available, so do not ask questions. "
              "Say which command you ran.")
    r = run([*base, "-p", prompt], cwd=t, timeout=args.agent_timeout)
    print("    agent said: " + out(r).strip().replace("\n", " ")[:300])
    if r.returncode != 0 or not (t / "sys42/method/install-manifest.json").is_file():
        record("INCONCLUSIVE", "Claude Code did not finish the install", f"exit {r.returncode}")
        return None
    verify_kit("claude install", t, tag)

    stage("Agent session: Claude Code runs Bootstrap")
    r = run([*base, "-p", BOOTSTRAP_PROMPT], cwd=t, timeout=args.agent_timeout)
    print("    agent said: " + out(r).strip().replace("\n", " ")[:300])
    return check_bootstrap("claude bootstrap", t, r)


def stage_codex(tag, work, assets, args):
    exe = shutil.which("codex")
    stage("Agent session: Codex runs Bootstrap (kit installed from the release ZIP)")
    if not exe:
        record("INCONCLUSIVE", "codex not found on PATH")
        return
    t = work / "agent codex"
    git_init(t)
    r = installer(assets, "--zip", assets / "systems42-starter-kit.zip", "--target", t)
    if not check("kit installed for Codex", r.returncode == 0, out(r)[-200:]):
        return
    cmd = [exe, "exec", "-C", t, "-s", "workspace-write"]
    if args.codex_model:
        cmd += ["-m", args.codex_model]
    r = run([*cmd, BOOTSTRAP_PROMPT], cwd=t, timeout=args.agent_timeout)
    print("    agent said: " + out(r).strip().replace("\n", " ")[-300:])
    check_bootstrap("codex bootstrap", t, r)


def stage_bootstrap_only(key, title, args, build):
    """Run Bootstrap with an agent CLI in a kit installed from the release ZIP."""
    exe = shutil.which(key)
    stage(f"Agent session: {title} runs Bootstrap (kit installed from the release ZIP)")
    if not exe:
        record("INCONCLUSIVE", f"{key} not found on PATH")
        return
    t = args.work / f"agent {key}"
    git_init(t)
    r = installer(args.assets, "--zip", args.assets / "systems42-starter-kit.zip", "--target", t)
    if not check(f"kit installed for {title}", r.returncode == 0, out(r)[-200:]):
        return
    r = run(build(exe, t), cwd=t, timeout=args.agent_timeout)
    print("    agent said: " + out(r).strip().replace("\n", " ")[-300:])
    check_bootstrap(f"{key} bootstrap", t, r)


def stage_agy(args):
    def build(exe, t):
        cmd = [exe, "--mode", "accept-edits", "--print-timeout", f"{args.agent_timeout}s"]
        if args.agy_model:
            cmd += ["--model", args.agy_model]
        return [*cmd, "--print", BOOTSTRAP_PROMPT]
    stage_bootstrap_only("agy", "agy", args, build)


def stage_vibe(args):
    def build(exe, t):
        cmd = [exe, "--workdir", t, "--approval-policy", "accept-edits",
               "--time-limit", str(args.agent_timeout)]
        if args.vibe_model:
            cmd += ["--model", args.vibe_model]
        return [*cmd, "-p", BOOTSTRAP_PROMPT]
    stage_bootstrap_only("vibe", "Mistral Vibe", args, build)


def stage_opencode(args):
    def build(exe, t):
        cmd = [exe, "run", "--dir", t]
        if args.opencode_model:
            cmd += ["-m", args.opencode_model]
        return [*cmd, BOOTSTRAP_PROMPT]
    stage_bootstrap_only("opencode", "OpenCode", args, build)


def check_bootstrap(label, target, result):
    yaml = (target / "sys42/sys42.yaml").read_text(encoding="utf-8")
    goals = [g for g in (target / "sys42/spec/wiki/goals").glob("GOAL-001-*.md")
             if g.is_file() and g.stat().st_size > 0]
    named = re.search(r'^system_name:\s*"?Foo-Shop"?\s*$', yaml, re.M) is not None
    if named and goals and result.returncode == 0:
        check(f"{label}: system named and GOAL-001 written", True)
        lint = target / "sys42/method/scripts/metamodel-lint.py"
        try:
            import yaml as _yaml  # noqa: F401
        except ImportError:
            record("SKIP", f"{label}: metamodel lint", "PyYAML not installed")
            return True
        r = run([sys.executable, lint], cwd=target)
        check(f"{label}: metamodel lint passes", r.returncode == 0, out(r)[-300:])
        return True
    record("INCONCLUSIVE", f"{label}: agent did not finish the bootstrap files",
           f"named={named} goals={len(goals)} exit={result.returncode}")
    return False


def main():
    if sys.version_info < (3, 12):
        sys.exit("verify-release.py needs Python 3.12 or newer.")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter,
                                     allow_abbrev=False)
    parser.add_argument("--release", required=True, help="release tag, for example v0.1.0-rc.2")
    parser.add_argument("--claude", action="store_true", help="also run Claude Code sessions (costs money)")
    parser.add_argument("--codex", action="store_true", help="also run a Codex session (costs money)")
    parser.add_argument("--agy", action="store_true", help="also run an agy session (costs money; headless agy cannot approve shell commands, so this usually ends INCONCLUSIVE, run it interactively instead)")
    parser.add_argument("--vibe", action="store_true", help="also run a Mistral Vibe session (costs money)")
    parser.add_argument("--opencode", action="store_true", help="also run an OpenCode session (costs money)")
    parser.add_argument("--claude-model")
    parser.add_argument("--codex-model")
    parser.add_argument("--agy-model")
    parser.add_argument("--vibe-model")
    parser.add_argument("--opencode-model")
    parser.add_argument("--agent-timeout", type=int, default=900, help="seconds per agent session")
    parser.add_argument("--from", dest="previous", metavar="TAG",
                        help="also check update from this earlier release (FR-064)")
    parser.add_argument("--assets", type=Path,
                        help="take the candidate from this folder instead of GitHub Releases; "
                             "runs only the update check and needs --from")
    parser.add_argument("--keep", action="store_true", help="keep the working folder")
    args = parser.parse_args()
    for value in (args.release, args.previous):
        if value is not None and not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", value):
            sys.exit(f"Invalid release tag: {value!r}")
    if args.assets and (not args.previous or any(
            (args.claude, args.codex, args.agy, args.vibe, args.opencode))):
        sys.exit("--assets needs --from and runs no agent sessions.")
    if not shutil.which("git"):
        sys.exit("git is required.")

    agents = []
    if args.claude:
        agents.append("Claude Code: install through the setup skill, then Bootstrap (2 sessions)")
    if args.codex:
        agents.append("Codex: Bootstrap (1 session)")
    if args.agy:
        agents.append("agy: Bootstrap (1 session)")
    if args.vibe:
        agents.append("Mistral Vibe: Bootstrap (1 session)")
    if args.opencode:
        agents.append("OpenCode: Bootstrap (1 session)")
    if agents:
        agent_warning(agents)
        try:
            answer = input("Run these agent sessions? Type 'yes' to continue: ").strip()
        except EOFError:
            answer = ""
        if answer != "yes":
            sys.exit("Cancelled. Run again without --claude/--codex/--agy/--vibe/--opencode for the free checks only.")

    work = Path(tempfile.mkdtemp(prefix="sys42 verify "))
    print(f"Verifying {REPO} {args.release} on {platform.system()} {platform.release()}, "
          f"Python {platform.python_version()}\nWorking folder: {work}")
    try:
        assets = stage_assets(args.release, work, args.assets.resolve() if args.assets else None)
        if assets and args.assets:
            stage_update(args.previous, args.release, work, assets)
        elif assets:
            routes = stage_routes(args.release, work, assets)
            stage_rerun_and_conflict(args.release, assets, routes)
            stage_existing_repository(work, assets)
            stage_target_guards(args.release, work, assets)
            stage_tampering(args.release, work, assets)
            if args.previous:
                stage_update(args.previous, args.release, work, assets)
            if args.claude:
                stage_claude(args.release, work, assets, args)
            if args.codex:
                stage_codex(args.release, work, assets, args)
            args.work, args.assets = work, assets
            if args.agy:
                stage_agy(args)
            if args.vibe:
                stage_vibe(args)
            if args.opencode:
                stage_opencode(args)
    finally:
        failed = [r for r in RESULTS if r[0] == "FAIL"]
        unclear = [r for r in RESULTS if r[0] == "INCONCLUSIVE"]
        counts = {s: sum(1 for r in RESULTS if r[0] == s) for s in ("PASS", "FAIL", "INCONCLUSIVE", "SKIP", "NOTE")}
        print("\n== Summary: " + ", ".join(f"{n} {s}" for s, n in counts.items()))
        for status, name, detail in failed + unclear:
            print(f"  {status}: {name} {detail}")
        report = work / "report.txt"
        report.write_text("\n".join(f"{s}\t{n}\t{d}" for s, n, d in RESULTS), encoding="utf-8")
        code = 1 if failed else 3 if unclear else 0
        if code == 3:
            print("Exit code 3: a requested agent session did not complete, so it is not verified.")
        if failed or unclear or args.keep:
            print(f"Working folder kept: {work}")
        else:
            remove_tree(work)
    sys.exit(code)


if __name__ == "__main__":
    main()
