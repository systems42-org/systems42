#!/usr/bin/env python3
"""Build a Starter Kit ZIP or install it into a Git repository (Python 3.12+)."""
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


def check_name(name):
    p = PurePosixPath(name)
    if (p.is_absolute() or p.as_posix() != name or ".." in p.parts
            or any(re.search(r'[\\:*?"<>|\x00-\x1f]', part) or part.endswith((" ", "."))
                   or re.fullmatch(r"(?i:CON|PRN|AUX|NUL|COM[1-9]|LPT[1-9])(?:\..*)?", part)
                   for part in p.parts)):
        raise ValueError(f"Invalid Starter Kit path: {name!r}")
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
        try:
            top = Path(os.fsdecode(git(root, "rev-parse", "--show-toplevel")).strip()).resolve()
        except (OSError, subprocess.CalledProcessError):
            raise ValueError(
                f"{root} is not a Git repository. Run git init there, or add --init "
                "for a new or empty directory.") from None
        if top != root:
            raise ValueError("Install into the root of a Git repository")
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
    args = parser.parse_args()
    try:
        if args.command == "install" and args.expect_release and not args.zip:
            raise ValueError("--expect-release requires --zip")
        if args.command == "build":
            assemble(args.source.resolve(), args.out, release_tag(args.release))
            return
        check_install_target(args.target.absolute())
        if args.source:
            source = args.source.resolve()
            revision = git(source, "rev-parse", "HEAD").decode().strip()
            tags = git(source, "tag", "--points-at", "HEAD").decode().splitlines()
            clean = not git(source, "status", "--porcelain", "--untracked-files=no")
            version = tags[0] if clean and len(tags) == 1 else f"dev-{revision}"
            files = checkout_payload(source, version)
        elif args.zip:
            files = read_kit(args.zip.read_bytes(), args.expect_release)
        else:
            data, version = release_zip(args.release)
            files = read_kit(data, version)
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
