#!/usr/bin/env python3
"""Build a Starter Kit ZIP, install it into a Git repository, or update an installed kit (Python 3.12+)."""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat
import subprocess
import sys
import tempfile
from urllib.error import HTTPError
from urllib.request import Request, urlopen
import zipfile

REPO = "systems42-org/systems42"
DASHBOARD = "systems42-org/systems42-dashboard"
ZIP_NAME = "systems42-starter-kit.zip"
SKILL_ZIP_NAME = "sys42-install.zip"
INSTALLER_NAME = "install.py"
CHECKSUMS = "SHA256SUMS"
MANIFEST = "sys42/method/install-manifest.json"
LAUNCHER = "sys42/dashboard.sh"
PIN = "sys42/method/dashboard-release.json"
AGENTS = "AGENTS.md"
BEGIN = b"<!-- sys42:begin (managed by Systems42; do not edit inside) -->"
END = b"<!-- sys42:end -->"
PRODUCT_FOLDERS = ("sys42/method/", ".agents/skills/", ".claude/skills/")
PRODUCT_FILES = {LAUNCHER}
STARTER_FILES = {
    AGENTS, "CLAUDE.md", ".gitignore", "sys42/sys42.yaml", "sys42/spec/index.md",
    "sys42/custom/templates/README.md", "sys42/custom/stereotypes/README.md",
}
TAG = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def json_bytes(value):
    return (json.dumps(value, indent=2, sort_keys=True) + "\n").encode()


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args], stderr=subprocess.PIPE)


def https(url):
    with urlopen(Request(url, headers={"User-Agent": "Systems42 installer"}), timeout=30) as reply:
        return reply.read()


def release_tag(tag):
    if not tag:
        tag = json.loads(https(f"https://api.github.com/repos/{REPO}/releases/latest"))["tag_name"]
    if not TAG.fullmatch(tag):
        raise ValueError(f"Invalid release tag: {tag!r}")
    return tag


def checksums(text):
    result = {}
    for line in text.decode("ascii").splitlines():
        match = re.fullmatch(r"([0-9a-f]{64})  ([A-Za-z0-9._-]+)", line)
        if not match or match[2] in result:
            raise ValueError("Invalid or duplicate release checksum")
        result[match[2]] = match[1]
    return result


def release_zip(tag):
    tag = release_tag(tag)
    url = f"https://github.com/{REPO}/releases/download/{tag}"
    expected = checksums(https(f"{url}/{CHECKSUMS}")).get(ZIP_NAME)
    data = https(f"{url}/{ZIP_NAME}")
    if sha(data) != expected:
        raise ValueError(f"Missing or mismatched checksum for {ZIP_NAME}")
    return data, tag


def is_link(path):
    return path.is_symlink() or path.is_junction()


def owner(name):
    if name == AGENTS:
        return "shared"
    if name in PRODUCT_FILES or name.startswith(PRODUCT_FOLDERS):
        return "systems42"
    if (name in STARTER_FILES or name.startswith("sys42/.obsidian/")
            or (name.startswith("sys42/spec/") and name.endswith("/.gitkeep"))):
        return "project"
    raise ValueError(f"Unexpected Starter Kit path: {name}")


def check_path(name):
    p = PurePosixPath(name)
    if (p.is_absolute() or p.as_posix() != name or ".." in p.parts
            or any(re.search(r'[\\:*?"<>|\x00-\x1f]', part) or part.endswith((" ", "."))
                   or re.fullmatch(r"(?i:CON|PRN|AUX|NUL|COM[1-9]|LPT[1-9])(?:\..*)?", part)
                   for part in p.parts)):
        raise ValueError(f"Invalid Starter Kit path: {name!r}")


def check_name(name):
    check_path(name)
    if name != MANIFEST:
        owner(name)


def tracked(root):
    return [os.fsdecode(n) for n in git(root, "ls-files", "-z").split(b"\0") if n]


def managed_block(data):
    lines = data.splitlines(keepends=True)
    starts = [i for i, line in enumerate(lines) if line.startswith(b"<!-- sys42:begin")]
    ends = [i for i, line in enumerate(lines) if line.rstrip(b"\r\n") == END]
    if not starts and not ends:
        return None
    if len(starts) != 1 or len(ends) != 1 or starts[0] >= ends[0]:
        raise ValueError("Invalid Systems42 block in AGENTS.md")
    return b"".join(lines[starts[0]:ends[0] + 1])


def checkout_payload(root, version):
    paths = tracked(root)
    config = (root / "sys42/sys42.yaml").read_text(encoding="utf-8")
    match = re.search(r'^dashboard_version:\s*"?([0-9][0-9A-Za-z.+-]*)', config, re.M)
    pin = json.loads((root / PIN).read_text(encoding="utf-8"))
    launcher = (root / LAUNCHER).read_bytes()
    if not match or match[1] != pin["version"] or sha(launcher) != pin["launcher_sha256"]:
        raise ValueError("The checked-in dashboard launcher does not match the recorded release pin")
    files = {}
    for name in paths:
        path = root / name
        if (name.startswith((".claude/skills/", ".agents/skills/sys42-install/"))
                or name in (AGENTS, "CLAUDE.md", ".gitignore", MANIFEST, LAUNCHER)
                or name in ("sys42/.obsidian/workspace.json", "sys42/.obsidian/workspace-mobile.json")):
            continue
        if (name not in PRODUCT_FILES and name not in STARTER_FILES
                and not name.startswith(PRODUCT_FOLDERS + ("sys42/.obsidian/",))):
            continue
        check_name(name)
        if is_link(path) or any(is_link(p) for p in path.parents if root in p.parents):
            raise ValueError(f"Linked product file: {name}")
        files[name] = (path.read_bytes(), 0o755 if name.endswith(".sh") else 0o644)
        if name.startswith(".agents/skills/"):
            files[".claude/skills/" + name.removeprefix(".agents/skills/")] = files[name]
    block = managed_block((root / AGENTS).read_bytes())
    if not block:
        raise ValueError("No Systems42 block in source AGENTS.md")
    files[AGENTS] = (block, 0o644)
    files["CLAUDE.md"] = (b"@AGENTS.md\n", 0o644)
    files[".gitignore"] = (b".DS_Store\n__pycache__/\nsys42/.obsidian/workspace.json\n"
                           b"sys42/.obsidian/workspace-mobile.json\n", 0o644)
    files[LAUNCHER] = (launcher, 0o755)
    sections = sorted({p.split("/")[3] for p in paths if p.startswith("sys42/spec/wiki/")})
    for folder in ["raw", "raw/assets", "raw/captured", "raw/sources", *(f"wiki/{x}" for x in sections)]:
        files[f"sys42/spec/{folder}/.gitkeep"] = (b"", 0o644)
    headings = [(line + "\n\n") for line in (root / "sys42/spec/index.md").read_text(
        encoding="utf-8").splitlines() if line.startswith("## ")]
    files["sys42/spec/index.md"] = (("# Index\n\n" + "".join(headings)).encode(), 0o644)
    files["sys42/sys42.yaml"] = (
        f'system_name: "Systems42"\ntagline: ""\nlanguage: "en"\ndashboard_version: "{pin["version"]}"\n'.encode(),
        0o644,
    )
    manifest = {
        "format": 1,
        "release": version,
        "dashboard": pin,
        "files": {name: {"sha256": sha(data), "owner": owner(name), "mode": mode}
                  for name, (data, mode) in files.items()},
    }
    files[MANIFEST] = (json_bytes(manifest), 0o644)
    return files


def make_zip(files):
    stream = io.BytesIO()
    with zipfile.ZipFile(stream, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for name, (data, mode) in sorted(files.items()):
            entry = zipfile.ZipInfo(name)
            entry.create_system = 3
            entry.external_attr = (stat.S_IFREG | mode) << 16
            archive.writestr(entry, data, compress_type=zipfile.ZIP_DEFLATED)
    return stream.getvalue()


def read_kit(data, version=None):
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        names = archive.namelist()
        if len(set(n.casefold() for n in names)) != len(names):
            raise ValueError("Duplicate or case-conflicting ZIP paths")
        for name in names:
            check_name(name)
        manifest_data = archive.read(MANIFEST)
        manifest = json.loads(manifest_data)
        if manifest["format"] != 1 or (version is not None and manifest["release"] != version):
            raise ValueError("Unexpected kit format or release")
        entries = manifest["files"]
        if set(entries) | {MANIFEST} != set(names) or not (
            STARTER_FILES | PRODUCT_FILES | {PIN}
        ) <= set(entries):
            raise ValueError("ZIP inventory does not match the manifest")
        files = {MANIFEST: (manifest_data, 0o644)}
        for name, record in entries.items():
            body = archive.read(name)
            if (record["sha256"] != sha(body) or record["owner"] != owner(name)
                    or record["mode"] not in (0o644, 0o755)):
                raise ValueError(f"Invalid manifest entry or checksum for {name}")
            files[name] = (body, record["mode"])
        if (json.loads(files[PIN][0]) != manifest["dashboard"]
                or sha(files[LAUNCHER][0]) != manifest["dashboard"]["launcher_sha256"]):
            raise ValueError("Dashboard launcher does not match its pin")
        return files


def git_root(root):
    try:
        top = Path(os.fsdecode(git(root, "rev-parse", "--show-toplevel")).strip()).resolve()
    except (OSError, subprocess.CalledProcessError):
        raise ValueError(
            f"{root} is not a Git repository. Run git init there, or add --init "
            "for a new or empty directory.") from None
    if top != root:
        raise ValueError("Install into the root of a Git repository")


def check_install_target(target):
    """Refuse a likely prefix of a sibling path split at whitespace."""
    if not target.name or not target.parent.is_dir():
        return
    prefix = target.name.casefold()
    siblings = []
    for sibling in target.parent.iterdir():
        name = sibling.name.casefold()
        if (name.startswith(prefix) and name[len(prefix):len(prefix) + 1].isspace()
                and sibling.is_dir()):
            siblings.append(sibling)
    if siblings:
        candidates = [target, *sorted(siblings)]
        displayed = "\n".join(f"  {path}" for path in candidates)
        raise ValueError(
            f"Ambiguous target:\n{displayed}\n"
            "Confirm the complete target path before retrying."
        )


def plan_install(root, files):
    writes = {}
    rewrite = None
    needs_claude_import = False
    for name, (data, mode) in sorted(files.items()):
        path = root / name
        for parent in path.parents:
            if parent == root:
                break
            if is_link(parent) or (parent.exists() and not parent.is_dir()):
                raise ValueError(f"Installation conflict: {parent.relative_to(root)}")
        if is_link(path) or (path.exists() and not path.is_file()):
            raise ValueError(f"Installation conflict: {name}")
        if not path.exists():
            writes[path] = (data, mode)
            continue
        existing = path.read_bytes()
        if name == "CLAUDE.md":
            needs_claude_import = not any(
                line.strip() in (b"@AGENTS.md", b"@./AGENTS.md") for line in existing.splitlines()
            )
            continue  # repository-owned
        if name == ".gitignore":
            continue  # repository-owned
        if existing == data:
            continue
        if name == AGENTS:
            block = managed_block(existing)
            if block is None:
                eol = b"\r\n" if b"\r\n" in existing else b"\n"
                separator = b"" if not existing else eol if existing.endswith(b"\n") else eol * 2
                rewrite = (path, existing, existing + separator + data.replace(b"\n", eol))
                continue
            if block.replace(b"\r\n", b"\n") == data:
                continue
        raise ValueError(f"Installation conflict: {name}")
    return writes, rewrite, needs_claude_import


def install(root, files, initialize):
    if initialize:
        if root.exists() and any(root.iterdir()):
            raise ValueError("--init requires a new or empty directory")
    else:
        git_root(root)
    writes, rewrite, needs_claude_import = plan_install(root, files)
    created, folders = [], []
    try:
        for path, (data, mode) in writes.items():
            missing = []
            for folder in path.parents:
                if folder.exists():
                    break
                missing.append(folder)
            for folder in reversed(missing):
                folder.mkdir()
                folders.append(folder)
            with path.open("xb") as out:
                created.append(path)
                out.write(data)
            path.chmod(mode)
        if rewrite:
            path, before, after = rewrite
            if path.read_bytes() != before:
                raise ValueError("AGENTS.md changed during installation")
            with tempfile.NamedTemporaryFile(dir=root, delete=False) as out:
                temp = Path(out.name)
                try:
                    out.write(after)
                    out.close()
                    temp.chmod(stat.S_IMODE(path.stat().st_mode))
                    temp.replace(path)
                finally:
                    temp.unlink(missing_ok=True)
        if initialize:
            # Prepare Git metadata separately, so a failed init leaves the
            # target empty and the exact same command can be retried.
            with tempfile.TemporaryDirectory(dir=root) as staging:
                git(Path(staging), "init", "-q")
                (Path(staging) / ".git").rename(root / ".git")
    except (OSError, ValueError, subprocess.CalledProcessError):
        for path in reversed(created):
            path.unlink()
        for folder in reversed(folders):
            folder.rmdir()
        raise
    return needs_claude_import


# --- update -----------------------------------------------------------------
#
# A three-way comparison per path: base (the installed manifest), local (the
# working tree) and target (the selected kit). Absence is a state of its own.
# The update plans everything first and writes nothing if anything conflicts.

OWNERS = ("systems42", "project", "shared")
VERSION_LINE = re.compile(rb'^dashboard_version:[ \t]*"?([0-9][0-9A-Za-z.+-]*)"?', re.M)
WINDOWS = os.name == "nt"


class UpdateStopped(ValueError):
    """The update cannot go ahead; nothing was written."""

    def __init__(self, problems):
        self.problems = problems
        super().__init__("Update stopped; nothing was changed:\n" + "\n".join(f"  {p}" for p in problems)
                         + "\nResolve these, commit or stash your edits, and run update again.")


def is_text(data):
    if b"\0" in data:
        return False
    try:
        data.decode("utf-8")
    except UnicodeDecodeError:
        return False
    return True


def executable(mode):
    return bool(mode & 0o100)


def matches(local, entry):
    """True if a local state (bytes, mode) or None equals a manifest entry or None."""
    if local is None or entry is None:
        return local is None and entry is None
    data, mode = local
    if sha(data) != entry["sha256"] and not (
            is_text(data) and b"\r\n" in data and sha(data.replace(b"\r\n", b"\n")) == entry["sha256"]):
        return False
    return WINDOWS or executable(mode) == executable(entry["mode"])


def same_entry(a, b):
    if a is None or b is None:
        return a is None and b is None
    return a["sha256"] == b["sha256"] and executable(a["mode"]) == executable(b["mode"])


def check_local_path(root, name):
    """Return a problem if a path or one of its parents is linked or not what it should be."""
    path = root / name
    for parent in path.parents:
        if parent == root:
            break
        if is_link(parent) or (parent.exists() and not parent.is_dir()):
            return f"linked or blocked path: {parent.relative_to(root).as_posix()}"
    if is_link(path) or (path.exists() and not path.is_file()):
        return f"linked or blocked path: {name}"
    return None


def read_state(path):
    if is_link(path) or not path.exists():
        return None
    return path.read_bytes(), stat.S_IMODE(path.stat().st_mode)


def validate_installed(manifest):
    """Check the installed baseline as strictly as a downloaded kit's manifest."""
    if not isinstance(manifest, dict) or manifest.get("format") != 1:
        raise ValueError("unsupported manifest format")
    if not isinstance(manifest.get("release"), str) or not isinstance(manifest.get("files"), dict):
        raise ValueError("missing release or files")
    dashboard = manifest.get("dashboard")
    if not isinstance(dashboard, dict) or not isinstance(dashboard.get("version"), str):
        raise ValueError("missing dashboard pin")
    folded = {}
    for name, entry in manifest["files"].items():
        check_name(name)  # only paths a Starter Kit can ship; the recorded owner stays authoritative
        if name == MANIFEST:
            raise ValueError("the manifest lists itself")
        if name.casefold() in folded:
            raise ValueError(f"case-conflicting paths: {folded[name.casefold()]}, {name}")
        folded[name.casefold()] = name
        if (not isinstance(entry, dict) or entry.get("owner") not in OWNERS
                or (entry["owner"] == "shared") != (name == AGENTS)
                or not re.fullmatch(r"[0-9a-f]{64}", str(entry.get("sha256")))
                or entry.get("mode") not in (0o644, 0o755)):
            raise ValueError(f"invalid entry for {name}")


def read_installed(root):
    problem = check_local_path(root, MANIFEST)
    if problem:
        raise UpdateStopped([problem])
    path = root / MANIFEST
    if not path.is_file():
        raise ValueError(f"No installed Starter Kit in {root}: {MANIFEST} is missing. Use install first.")
    snapshot = read_state(path)
    try:
        manifest = json.loads(snapshot[0])
        validate_installed(manifest)
    except (ValueError, TypeError, AttributeError) as exc:
        raise UpdateStopped([f"invalid installed manifest {MANIFEST}: {exc}"]) from None
    return manifest, snapshot


def eol_of(data):
    return b"\r\n" if b"\r\n" in data else b"\n"


def plan_update(root, files, reset_dashboard=False):
    """Return (actions, notes, base, target). Raise UpdateStopped on any conflict."""
    base, base_snapshot = read_installed(root)
    target_data = files[MANIFEST][0]
    target = json.loads(target_data)
    old, new = base["files"], target["files"]
    problems, actions, notes = [], [], []

    for name in sorted(set(old) & set(new)):
        if old[name]["owner"] != new[name]["owner"]:
            problems.append(f"unsupported ownership change: {name} "
                            f"({old[name]['owner']} -> {new[name]['owner']})")
    folded = {}
    for name in sorted(set(old) | set(new)):
        other = folded.setdefault(name.casefold(), name)
        if other != name:
            problems.append(f"case-only rename between releases: {other} / {name}")

    def state(name):
        problem = check_local_path(root, name)
        if problem:
            problems.append(problem)
            return False
        return read_state(root / name)

    # Files owned by Systems42: the three-way rules.
    for name in sorted(set(old) | set(new)):
        b, t = old.get(name), new.get(name)
        if (b or t)["owner"] != "systems42":
            continue
        local = state(name)
        if local is False:
            continue
        if matches(local, t):
            continue
        if matches(local, b):
            if t is None:
                actions.append(("delete", name, local, None))
            else:
                actions.append(("write", name, local, files[name]))
        elif same_entry(b, t):
            continue  # a local edit the release leaves alone
        elif local is None:
            problems.append(f"conflict: {name} (missing locally, changed in the release)")
        elif b is None:
            problems.append(f"conflict: {name} (exists locally, new in the release)")
        elif t is None:
            problems.append(f"conflict: {name} (edited locally, removed in the release)")
        else:
            problems.append(f"conflict: {name} (edited locally, changed in the release)")

    # Project files: only new ones are created; nothing is changed or removed.
    for name in sorted(n for n, e in new.items() if e["owner"] == "project"):
        if name in old:
            continue
        local = state(name)
        if local is None:
            actions.append(("write", name, None, files[name]))

    # AGENTS.md: only the managed block, compared with LF line endings.
    local = state(AGENTS) if AGENTS in new else False
    if local is not False:
        b, t = old.get(AGENTS), new[AGENTS]
        block = current = None
        try:
            block = None if local is None else managed_block(local[0])
        except ValueError as exc:
            problems.append(f"{AGENTS}: {exc}")
            local = False
        if block is not None:
            current = (block.replace(b"\r\n", b"\n"), 0o644)
        if local is False or matches(current, t):
            pass
        elif current is not None and matches(current, b):
            new_block = files[AGENTS][0].replace(b"\n", eol_of(local[0]))
            actions.append(("write", AGENTS, local, (local[0].replace(block, new_block, 1), local[1])))
        elif same_entry(b, t):
            pass  # a local edit, or a removed block, the release leaves alone
        elif local is None:
            problems.append(f"conflict: {AGENTS} (missing locally, Systems42 block changed in the release)")
        elif current is None:
            problems.append(f"conflict: {AGENTS} (no Systems42 block, block changed in the release)")
        else:
            problems.append(f"conflict: {AGENTS} (Systems42 block edited locally, changed in the release)")

    # dashboard_version: kept when overridden, unless the human resets it.
    config = "sys42/sys42.yaml"
    installed_pin, target_pin = base["dashboard"]["version"], target["dashboard"]["version"]
    local = state(config)
    if local is not False:
        match = VERSION_LINE.search(local[0]) if local else None
        value = match[1].decode() if match else None
        if value is None:
            notes.append(f"{config} has no readable dashboard_version; set it to \"{target_pin}\" yourself.")
        elif value != target_pin:
            if value == installed_pin or reset_dashboard:
                after = local[0][:match.start(1)] + target_pin.encode() + local[0][match.end(1):]
                actions.append(("write", config, local, (after, local[1])))
                notes.append(f"dashboard_version: {value} -> {target_pin}")
            else:
                notes.append(f"Kept your dashboard_version {value}; this release was tested with "
                             f"{target_pin}. Run update with --reset-dashboard to switch.")

    if problems:
        raise UpdateStopped(problems)
    # The manifest is compared with the snapshot the plan was made from.
    if actions or base_snapshot[0] != target_data:
        actions.append(("write", MANIFEST, base_snapshot, (target_data, 0o644)))
    return actions, notes, base, target


class RollbackIncomplete(ValueError):
    pass


def replace_file(path, data, mode):
    """Replace or create path through a temporary file; a link at path is replaced, not followed."""
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as out:
        temp = Path(out.name)
    try:
        temp.write_bytes(data)
        temp.chmod(mode)
        temp.replace(path)
    finally:
        temp.unlink(missing_ok=True)


UNFINISHED = object()


def apply_update(root, actions):
    """Apply planned actions as one transaction; undo them on failure."""
    done, folders = [], []
    try:
        for kind, name, before, after in actions:
            path = root / name
            if check_local_path(root, name) or read_state(path) != before:
                raise ValueError(f"{name} changed during the update")
            if kind == "delete":
                path.unlink()
                done.append([name, before, None])
                continue
            if before is None:
                for folder in reversed([f for f in path.parents if root in f.parents and not f.exists()]):
                    folder.mkdir()
                    folders.append(folder)
                with path.open("xb") as out:
                    done.append([name, None, UNFINISHED])
                    out.write(after[0])
                path.chmod(after[1])
            else:
                replace_file(path, *after)
                done.append([name, before, UNFINISHED])
            done[-1][2] = read_state(path)
    except (OSError, ValueError) as exc:
        left = []
        for name, before, written in reversed(done):
            path = root / name
            try:
                current = read_state(path)
                if check_local_path(root, name) or (written is not UNFINISHED and current != written):
                    left.append(name)
                elif before is None:
                    path.unlink(missing_ok=True)
                else:
                    path.parent.mkdir(parents=True, exist_ok=True)
                    replace_file(path, *before)
            except OSError:
                left.append(name)
        for folder in reversed(folders):
            try:
                folder.rmdir()
            except OSError:
                pass
        if left:
            raise RollbackIncomplete(
                f"Update failed ({exc}). Rollback incomplete: these files changed during the update "
                "and were left as they are: " + ", ".join(left)) from exc
        raise
    # Remove folders that retired files left empty; a failure here changes nothing.
    for kind, name, _, _ in actions:
        if kind != "delete":
            continue
        for folder in (root / name).parents:
            try:
                if folder == root or any(folder.iterdir()):
                    break
                folder.rmdir()
            except OSError:
                break


# --- migration steps (FR-066) -----------------------------------------------
#
# A release that changes the metamodel ships one frozen step per version step,
# sys42/method/migrations/<from>-to-<to>.py (see the README there). update runs
# the steps between the installed and the target metamodel version before it
# updates the Systems42 files.

MIGRATIONS = "sys42/method/migrations/"
VERSION_FILE = "sys42/method/metamodel/metamodel-version.md"
STEP_NAME = re.compile(r"([0-9]+(?:\.[0-9]+)*)-to-([0-9]+(?:\.[0-9]+)*)\.py")
VERSION_FIELD = re.compile(rb'\A---\r?\n(?:.*\r?\n)*?version:[ \t]*"?([0-9]+(?:\.[0-9]+)*)"?[ \t]*\r?\n', re.M)


class MigrationFailed(ValueError):
    pass


def metamodel_version(data):
    match = VERSION_FIELD.match(data or b"")
    return match[1].decode() if match else None


def pending_steps(root, base, files):
    """Return [(from, to, name)] from the installed to the target metamodel version."""
    target = metamodel_version(files.get(VERSION_FILE, (None,))[0])
    if VERSION_FILE not in base["files"] or target is None:
        return []  # a kit without a metamodel version has no steps
    problem = check_local_path(root, VERSION_FILE)
    local = None if problem else read_state(root / VERSION_FILE)
    installed = metamodel_version(local[0]) if local else None
    if problem or installed is None or not matches(local, base["files"][VERSION_FILE]):
        raise UpdateStopped([f"cannot tell the installed metamodel version: {VERSION_FILE} "
                             "is missing or differs from the installed kit"])
    steps = {}
    for name in files:
        match = STEP_NAME.fullmatch(name[len(MIGRATIONS):]) if name.startswith(MIGRATIONS) else None
        if match:
            if match[1] in steps:
                raise UpdateStopped([f"two migration steps start at metamodel {match[1]}"])
            steps[match[1]] = (match[1], match[2], name)
    chain, current = [], installed
    while current != target:
        if current not in steps or len(chain) > len(steps):
            raise UpdateStopped([f"no migration path from metamodel {installed} to {target}"])
        chain.append(steps[current])
        current = steps[current][1]
    return chain


def linked(root, name):
    """True if a path or one of its parents inside the repository is a link."""
    path = root / name
    return any(is_link(p) for p in (path, *path.parents) if p != root and root in p.parents)


def project_path(name):
    """A path a step may move or rewrite: inside the repository, owned by the project."""
    check_path(name)
    if (name.split("/")[0] == ".git" or name == AGENTS or name in PRODUCT_FILES
            or within(name, PRODUCT_FOLDERS)):
        raise ValueError(f"a migration step may not touch {name}")
    return name


def within(name, paths):
    return any(name == p.rstrip("/") or name.startswith(p.rstrip("/") + "/") for p in paths)


def git_lines(root, *args):
    return [os.fsdecode(n) for n in git(root, *args, "-z").split(b"\0") if n]


def untracked(root):
    status = git(root, "status", "--porcelain=v1", "-z", "--untracked-files=all")
    return [os.fsdecode(e[3:]) for e in status.split(b"\0") if e.startswith(b"??")]


def changed_paths(root, since):
    """Every path changed since a commit: committed, staged, unstaged and untracked."""
    paths = set(git_lines(root, "diff", "--name-only", "--no-renames", since))
    status = git(root, "status", "--porcelain=v1", "-z", "--untracked-files=all", "--no-renames")
    paths.update(os.fsdecode(entry[3:]) for entry in status.split(b"\0") if entry)
    return paths


def run_step(script, command, root, timeout=600):
    try:
        result = subprocess.run([sys.executable, "-I", str(script), command, str(root)],
                                capture_output=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        raise MigrationFailed(f"{script.name} {command} timed out") from None
    if result.returncode:
        detail = (result.stderr or result.stdout).decode("utf-8", "replace").strip()[-500:]
        raise MigrationFailed(f"{script.name} {command} failed: {detail}")
    return result.stdout


def read_plan(output):
    try:
        plan = json.loads(output)
        moves = [(project_path(a), project_path(b)) for a, b in plan.get("moves", [])]
        rewrites = [project_path(n) for n in plan.get("rewrites", [])]
        decide = [str(d) for d in plan.get("decide", [])]
        blocked = [str(b) for b in plan.get("blocked", [])]
    except (ValueError, TypeError, AttributeError) as exc:
        raise MigrationFailed(f"invalid plan: {exc}") from None
    return moves, rewrites, decide, blocked


def commit(root, message, allow_empty=False):
    git(root, "commit", "-q", "-m", message, *(["--allow-empty"] if allow_empty else []))


def run_migrations(root, steps, files, declared, created):
    """Run every step; record the paths they may change in declared. Return report lines."""
    report = []
    with tempfile.TemporaryDirectory() as folder:
        for start, end, name in steps:
            script = Path(folder) / PurePosixPath(name).name
            script.write_bytes(files[name][0])
            label = f"Migrate: metamodel {start} to {end}"
            moves, rewrites, decide, blocked = read_plan(run_step(script, "plan", root))
            declared.update(p for move in moves for p in move)
            declared.update(rewrites)
            if blocked:
                raise MigrationFailed(f"step {start} to {end} cannot run: " + "; ".join(blocked))
            body = "".join(f"\n- {d}" for d in decide)
            body = f"\n\nLeft for a human to decide:{body}" if decide else ""
            committed = False
            for source, destination in moves:
                if linked(root, source) or linked(root, destination):
                    raise MigrationFailed(f"step {start} to {end}: linked path in {source} -> {destination}")
                if not (root / source).exists():
                    raise MigrationFailed(f"step {start} to {end}: cannot move missing {source}")
                if (root / destination).exists():
                    raise MigrationFailed(f"step {start} to {end}: {destination} already exists")
                if git(root, "ls-files", "-z", "--others", "--ignored", "--exclude-standard", "--", source):
                    raise MigrationFailed(f"step {start} to {end}: {source} holds ignored files; "
                                          "move or delete them first")
                parent = (root / destination).parent
                missing = [p for p in (parent, *parent.parents) if root in p.parents and not p.exists()]
                parent.mkdir(parents=True, exist_ok=True)
                created.extend(missing)
                git(root, "mv", "--", source, destination)
            if moves:
                staged = set(git_lines(root, "diff", "--cached", "--name-only", "--no-renames"))
                stray = sorted(p for p in staged if not within(p, [p for move in moves for p in move]))
                if stray:
                    raise MigrationFailed(f"step {start} to {end}: other staged changes: " + ", ".join(stray[:5]))
                commit(root, f"{label} (move){body}")
                committed = True
            unsafe = sorted(n for n in rewrites if linked(root, n))
            if rewrites:  # also new files: check-ignore matches paths that do not exist yet
                ignored = subprocess.run(["git", "-C", str(root), "check-ignore", "--no-index", "-z", "--stdin"],
                                         input="".join(n + "\0" for n in rewrites).encode(), capture_output=True)
                if ignored.returncode not in (0, 1):
                    raise MigrationFailed(ignored.stderr.decode("utf-8", "replace").strip())
                unsafe += [os.fsdecode(n) for n in ignored.stdout.split(b"\0") if n]
            if unsafe:
                raise MigrationFailed(f"step {start} to {end}: cannot rewrite a linked or ignored file: "
                                      + ", ".join(unsafe[:5]))
            run_step(script, "rewrite", root)
            changed = changed_paths(root, "HEAD")
            stray = sorted(p for p in changed if not within(p, rewrites))
            if stray:
                raise MigrationFailed(f"step {start} to {end} changed undeclared files: " + ", ".join(stray[:5]))
            if changed:
                git(root, "add", "--", *sorted(changed))
                commit(root, f"{label} (rewrite){body}")
                committed = True
            if decide and not committed:
                commit(root, f"{label} (decisions){body}", allow_empty=True)
            report.append(f"Migrated metamodel {start} to {end}.")
            report.extend(f"  To decide: {d}" for d in decide)
    return report


def reset_migrations(root, start, declared, created, reason):
    """Undo the migration steps if only their own paths changed; else stop and explain."""
    changed = changed_paths(root, start)
    unexpected = sorted(p for p in changed if not within(p, declared))
    if unexpected:
        raise RollbackIncomplete(
            f"Update failed ({reason}). Nothing was reset, because files outside the migration changed "
            f"meanwhile: {', '.join(unexpected[:5])}. Your project was at commit {start} before the "
            "update; recover from there by hand.") from None
    leftovers = [n for n in untracked(root) if n in changed and not linked(root, n)]
    git(root, "reset", "-q", "--hard", start)
    for name in leftovers:
        (root / name).unlink(missing_ok=True)
    for folder in sorted(created, key=lambda p: len(p.parts), reverse=True):
        if folder.is_dir() and not is_link(folder) and not any(folder.iterdir()):
            folder.rmdir()


def update(root, files, reset_dashboard=False):
    git_root(root)
    actions, notes, base, target = plan_update(root, files, reset_dashboard)
    steps = pending_steps(root, base, files)
    report = []
    if steps:
        if git(root, "status", "--porcelain", "--untracked-files=all").strip():
            raise UpdateStopped(["the working tree has uncommitted or untracked changes; "
                                 "commit or stash them before an update that migrates the project"])
        try:
            start = git(root, "rev-parse", "--verify", "HEAD").decode().strip()
        except subprocess.CalledProcessError:
            raise UpdateStopped(["the repository has no commit yet; commit the installed kit first"]) from None
        declared, created = set(), []
        try:
            report = run_migrations(root, steps, files, declared, created)
            actions, notes, base, target = plan_update(root, files, reset_dashboard)
            declared.update(name for _, name, _, _ in actions)
            apply_update(root, actions)
        except (OSError, ValueError, subprocess.CalledProcessError) as exc:
            if isinstance(exc, RollbackIncomplete):
                raise
            reason = exc.stderr.decode("utf-8", "replace").strip() if isinstance(
                exc, subprocess.CalledProcessError) and exc.stderr else str(exc)
            reset_migrations(root, start, declared, created, reason)
            raise MigrationFailed(f"Update stopped and reset to commit {start[:12]}: {reason}") from None
    elif not actions:
        return f"Systems42 {target['release']} is already installed; nothing to update.", notes
    else:
        apply_update(root, actions)
    counts = {"replaced": 0, "added": 0, "removed": 0}
    for kind, name, before, _ in actions:
        if name == MANIFEST:
            continue
        counts["removed" if kind == "delete" else "added" if before is None else "replaced"] += 1
    summary = ", ".join(f"{n} {k}" for k, n in counts.items())
    return f"Updated Systems42 from {base['release']} to {target['release']}: {summary}.", report + notes


def assemble(root, output, tag):
    output.mkdir(parents=True, exist_ok=True)
    files = checkout_payload(root, tag)
    (output / ZIP_NAME).write_bytes(make_zip(files))
    (output / INSTALLER_NAME).write_bytes(Path(__file__).read_bytes())
    # The setup skill is a separate download. A project may already have it
    # installed locally when the user requests a different kit release.
    skill = root / ".agents/skills/sys42-install"
    (output / SKILL_ZIP_NAME).write_bytes(make_zip({
        f"sys42-install/{name}": ((skill / name).read_bytes(), 0o644)
        for name in ("SKILL.md", "install_release.py")
    }))
    (output / CHECKSUMS).write_text("".join(
        f"{sha((output / name).read_bytes())}  {name}\n"
        for name in (INSTALLER_NAME, ZIP_NAME, SKILL_ZIP_NAME)
    ), encoding="ascii", newline="\n")


def main():
    if sys.version_info < (3, 12):
        sys.exit("Systems42 installer requires Python 3.12 or newer.")
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    builder = commands.add_parser("build", help="assemble release files from a checkout")
    builder.add_argument("--source", type=Path, default=Path.cwd())
    builder.add_argument("--out", type=Path, required=True)
    builder.add_argument("--release", required=True)
    installer = commands.add_parser("install", help="install into a Git repository")
    installer.add_argument("--target", type=Path, default=Path.cwd())
    installer.add_argument("--init", action="store_true", help="initialize a new or empty directory")
    choice = installer.add_mutually_exclusive_group()
    choice.add_argument("--source", type=Path, help="use a Systems42 checkout")
    choice.add_argument("--zip", type=Path, help="use a local Starter Kit ZIP")
    choice.add_argument("--release", help="download a release tag (default: latest stable)")
    installer.add_argument("--expect-release", help=argparse.SUPPRESS)
    updater = commands.add_parser("update", help="move an installed kit to another release")
    updater.add_argument("--target", type=Path, default=Path.cwd())
    source = updater.add_mutually_exclusive_group()
    source.add_argument("--source", type=Path, help="use a Systems42 checkout")
    source.add_argument("--zip", type=Path, help="use a local Starter Kit ZIP")
    source.add_argument("--release", help="download a release tag (default: latest stable)")
    updater.add_argument("--reset-dashboard", action="store_true",
                         help="set dashboard_version to the release's tested version, replacing an override")
    args = parser.parse_args()
    try:
        if args.command == "install" and args.expect_release and not args.zip:
            raise ValueError("--expect-release requires --zip")
        if args.command == "build":
            assemble(args.source.resolve(), args.out, release_tag(args.release))
            return
        if args.command == "install":
            check_install_target(args.target.absolute())
        if args.source:
            source = args.source.resolve()
            revision = git(source, "rev-parse", "HEAD").decode().strip()
            tags = git(source, "tag", "--points-at", "HEAD").decode().splitlines()
            clean = not git(source, "status", "--porcelain", "--untracked-files=no")
            version = tags[0] if clean and len(tags) == 1 else f"dev-{revision}"
            files = checkout_payload(source, version)
        elif args.zip:
            files = read_kit(args.zip.read_bytes(), getattr(args, "expect_release", None))
        else:
            data, version = release_zip(args.release)
            files = read_kit(data, version)
        if args.command == "update":
            message, notes = update(args.target.resolve(), files, args.reset_dashboard)
            for note in notes:
                print(note, file=sys.stderr)
            print(message)
            return
        needs_claude_import = install(args.target.resolve(), files, args.init)
        if needs_claude_import:
            print("Kept the existing CLAUDE.md. To load the Systems42 instructions in Claude Code, "
                  "make sure it imports AGENTS.md with @AGENTS.md.", file=sys.stderr)
        print(f"Systems42 is installed in {args.target.resolve()}. Start Bootstrap in that repository.")
    except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError, zipfile.BadZipFile) as exc:
        if isinstance(exc, HTTPError) and exc.code == 404:
            release = f"release {args.release!r}" if args.release else "the latest stable release"
            parser.exit(1, f"Systems42 installer: Could not find the Starter Kit for {release} (HTTP 404). "
                        "Check GitHub Releases, or install with --source from a Systems42 checkout "
                        "or --zip from a local Starter Kit.\n")
        parser.exit(1, f"Systems42 installer: {exc}\n")


if __name__ == "__main__":
    main()
