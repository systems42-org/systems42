"""Exercise release assembly and install against disposable Git repositories."""
import hashlib
import importlib.util
import json
import re
import shutil
import os
from contextlib import redirect_stderr
from io import StringIO
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile
from unittest.mock import patch
from urllib.error import HTTPError

ROOT = Path(__file__).resolve().parents[2]
INSTALLER = ROOT / "sys42/method/scripts/install.py"
SETUP = ROOT / ".agents/skills/sys42-install/install_release.py"


def run(*argv, cwd=ROOT, success=True):
    result = subprocess.run(argv, cwd=cwd, capture_output=True, text=True)
    if success and result.returncode:
        raise AssertionError(result.stdout + result.stderr)
    return result


def load_script(path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class StarterKitTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.temp.cleanup)
        cls.work = Path(cls.temp.name)
        cls.release = cls.work / "release"
        run(sys.executable, str(INSTALLER), "build", "--release", "v0.0.0-test", "--out", str(cls.release))

    def repo(self):
        target = Path(tempfile.mkdtemp(prefix="project space ", dir=self.work))
        run("git", "init", "-q", cwd=target)
        return target

    def install_zip(self, target, success=True):
        return run(sys.executable, str(self.release / "install.py"), "install",
                   "--zip", str(self.release / "systems42-starter-kit.zip"),
                   "--target", str(target), success=success)

    def verify_kit(self, target):
        manifest = json.loads((target / "sys42/method/install-manifest.json").read_text())
        for name, entry in manifest["files"].items():
            if entry["owner"] == "systems42":
                self.assertEqual(hashlib.sha256((target / name).read_bytes()).hexdigest(),
                                 entry["sha256"], name)
        self.assertEqual(list((target / "sys42/spec/wiki").rglob("*.md")), [])
        self.assertFalse((target / ".claude/skills/sys42-new-project").is_symlink())
        script = target / "sys42/method/scripts/new-page.py"
        run(sys.executable, str(script), "goal", "--stereotype", "vision", "--title",
            "First goal", cwd=target)
        self.assertTrue(list((target / "sys42/spec/wiki/goals").glob("GOAL-001-*.md")))

    def test_extract_and_checkout_match_released_payload(self):
        import zipfile
        extracted = self.work / "extracted"
        with zipfile.ZipFile(self.release / "systems42-starter-kit.zip") as archive:
            archive.extractall(extracted)
        run("git", "init", "-q", cwd=extracted)
        checkout = self.work / "checkout project"
        run(sys.executable, str(INSTALLER), "install", "--source", str(ROOT),
            "--target", str(checkout), "--init")
        zip_repo = self.repo()
        self.install_zip(zip_repo)
        for target in extracted, checkout, zip_repo:
            self.verify_kit(target)
        path = "sys42/method/install-manifest.json"
        disk = json.loads((checkout / path).read_text())["files"]
        release = json.loads((extracted / path).read_text())["files"]
        self.assertEqual(disk, release)

    def test_kit_keeps_the_executable_bit_git_records(self):
        with zipfile.ZipFile(self.release / "systems42-starter-kit.zip") as archive:
            files = json.loads(archive.read("sys42/method/install-manifest.json"))["files"]
        listing = subprocess.check_output(["git", "-C", str(ROOT), "ls-files", "-s"], text=True)
        executable = {line.split("\t", 1)[1] for line in listing.splitlines() if line.startswith("100755 ")}
        for name in ("sys42/method/scripts/metamodel-lint.py", "sys42/method/scripts/new-page.py"):
            self.assertIn(name, executable)
        for name, entry in files.items():
            if name in executable:
                self.assertEqual(entry["mode"], 0o755, name)

    def test_every_download_carries_the_licence(self):
        mit = (ROOT / "LICENSE-MIT").read_text(encoding="utf-8").strip()
        name = "sys42/method/LICENSE"
        with zipfile.ZipFile(self.release / "systems42-starter-kit.zip") as archive:
            licence = archive.read(name)
            entry = json.loads(archive.read("sys42/method/install-manifest.json"))["files"][name]
        self.assertEqual(entry["owner"], "systems42")
        self.assertEqual(entry["sha256"], hashlib.sha256(licence).hexdigest())
        text = licence.decode("utf-8").replace("\r\n", "\n")
        self.assertIn(mit, text)
        self.assertIn("The project's own, without conditions: sys42/spec/ and sys42/custom/.", text)
        self.assertIn("https://creativecommons.org/licenses/by-sa/4.0/", text)
        with zipfile.ZipFile(self.release / "sys42-install.zip") as archive:
            self.assertEqual(archive.read("sys42-install/LICENSE"), licence)
        script = (self.release / "install.py").read_text(encoding="utf-8")
        comment = "\n".join(line.removeprefix("#").removeprefix(" ") for line in script.splitlines()
                            if line.startswith("#"))
        self.assertIn(mit, comment)
        target = self.repo()
        self.install_zip(target)
        self.assertEqual((target / name).read_bytes(), licence)

    def test_install_preserves_existing_repository(self):
        target = self.repo()
        files = {
            "AGENTS.md": b"# Instructions\r\n\r\nKeep this exact prefix.\r\n",
            "CLAUDE.md": b"Our local Claude settings.\n",
            ".agents/skills/custom/SKILL.md": b"local skill\n",
            ".agents/skills/sys42-install/SKILL.md": b"setup skill from another release\n",
            "README.md": b"Our own project\n",
            ".gitignore": b"local.ignore\n",
        }
        for name, data in files.items():
            path = target / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        result = self.install_zip(target)
        self.assertIn("Kept the existing CLAUDE.md", result.stderr)
        self.assertIn("@AGENTS.md", result.stderr)
        self.install_zip(target)
        for name, data in files.items():
            installed = (target / name).read_bytes()
            if name == "AGENTS.md":
                self.assertTrue(installed.startswith(data))
                self.assertEqual(installed.count(b"<!-- sys42:begin"), 1)
            else:
                self.assertEqual(installed, data)
        self.verify_kit(target)

    def test_checkout_refuses_truncated_target_before_writing(self):
        parent = self.work / "ambiguous targets"
        parent.mkdir()
        shorter = parent / "target"
        intended = parent / "target project"
        intended.mkdir()
        run("git", "init", "-q", cwd=intended)

        base = [sys.executable, str(INSTALLER), "install", "--source", str(ROOT), "--target"]
        result = run(*base, str(shorter), "--init", success=False)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Ambiguous target", result.stderr)
        self.assertIn(str(intended), result.stderr)
        self.assertFalse(shorter.exists())

        shorter.mkdir()
        run("git", "init", "-q", cwd=shorter)
        result = run(*base, str(shorter), success=False)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Ambiguous target", result.stderr)
        self.assertEqual({p.name for p in shorter.iterdir()}, {".git"})
        self.assertEqual({p.name for p in intended.iterdir()}, {".git"})

        run(*base, str(intended))
        self.assertTrue((intended / "sys42/method/install-manifest.json").is_file())
        self.assertEqual({p.name for p in shorter.iterdir()}, {".git"})

        for route in (["--zip", str(self.release / "systems42-starter-kit.zip")],
                      ["--source", str(ROOT)]):
            result = run(sys.executable, str(INSTALLER), "install", *route,
                         "--target", str(shorter), success=False)
            self.assertIn("Ambiguous target", result.stderr)

    def test_target_without_git_repository_explains_the_fix(self):
        missing = self.work / "no repository"
        missing.mkdir()
        result = self.install_zip(missing, success=False)
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn("returned non-zero", result.stderr)
        self.assertIn("is not a Git repository", result.stderr)
        self.assertIn("git init", result.stderr)
        self.assertEqual(list(missing.iterdir()), [])
        self.assertFalse((self.work / "never created").exists())
        result = self.install_zip(self.work / "never created", success=False)
        self.assertIn("is not a Git repository", result.stderr)
        self.assertFalse((self.work / "never created").exists())

    def test_conflict_prevents_any_install_write(self):
        target = self.repo()
        conflict = target / ".agents/skills/sys42-new-project/SKILL.md"
        conflict.parent.mkdir(parents=True)
        conflict.write_bytes(b"project-owned")
        result = self.install_zip(target, success=False)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("sys42-new-project", result.stderr)
        self.assertEqual(conflict.read_bytes(), b"project-owned")
        self.assertFalse((target / "sys42").exists())
        self.assertFalse((target / "AGENTS.md").exists())

    def test_git_init_failure_leaves_empty_target_retryable(self):
        installer = load_script(INSTALLER)
        target = self.work / "init retry"
        target.mkdir()
        files = installer.read_kit((self.release / "systems42-starter-kit.zip").read_bytes())
        with patch.object(installer, "git", side_effect=subprocess.CalledProcessError(1, ["git"])):
            with self.assertRaises(subprocess.CalledProcessError):
                installer.install(target, files, initialize=True)
        self.assertEqual(list(target.iterdir()), [])
        installer.install(target, files, initialize=True)
        self.assertTrue((target / ".git").is_dir())
        self.assertIn(b"__pycache__/", (target / ".gitignore").read_bytes())

    def test_terminal_tag_uses_release_checksum_and_checks_manifest_tag(self):
        installer = load_script(INSTALLER)
        tag = "v0.0.0-test"
        urls = []

        def fetch(url):
            urls.append(url)
            name = url.rsplit("/", 1)[-1]
            return (self.release / name).read_bytes()

        with patch.object(installer, "https", side_effect=fetch):
            body, resolved = installer.release_zip(tag)
        self.assertEqual(resolved, tag)
        self.assertTrue(all(f"/{tag}/" in url for url in urls))
        self.assertTrue(installer.read_kit(body, resolved))
        with self.assertRaisesRegex(ValueError, "format or release"):
            installer.read_kit(body, "v9.9.9")

    def test_checksums_list_every_download_including_the_setup_skill(self):
        listed = dict(line.split("  ")[::-1] for line in
                      (self.release / "SHA256SUMS").read_text(encoding="ascii").splitlines())
        self.assertEqual(set(listed), {"install.py", "systems42-starter-kit.zip", "sys42-install.zip"})
        for name, digest in listed.items():
            self.assertEqual(hashlib.sha256((self.release / name).read_bytes()).hexdigest(), digest, name)

    def test_setup_checks_both_downloads_before_invoking_installer(self):
        setup = load_script(SETUP)
        target = self.repo()
        base = (self.release / "SHA256SUMS").read_bytes()
        for bad in ("install.py", "systems42-starter-kit.zip", "SHA256SUMS"):
            with self.subTest(bad=bad), patch.object(setup.subprocess, "run") as invoke:
                def fetch(url):
                    name = url.rsplit("/", 1)[-1]
                    return b"" if name == bad else (self.release / name).read_bytes()

                with self.assertRaisesRegex(ValueError, "checksum"):
                    setup.install(target, "v0.0.0-test", fetch=fetch)
                invoke.assert_not_called()
        self.assertFalse((target / "sys42").exists())

        def fetch(url):
            if url.endswith("/latest"):
                return b'{"tag_name": "v0.0.0-test"}'
            self.assertIn("/v0.0.0-test/", url)
            name = url.rsplit("/", 1)[-1]
            return base if name == "SHA256SUMS" else (self.release / name).read_bytes()

        setup.install(target, None, fetch=fetch)
        self.verify_kit(target)

    def test_release_404_explains_how_to_install_from_a_checkout(self):
        installer = load_script(INSTALLER)
        setup = load_script(SETUP)
        # The setup function binds its fetch callback when defined.
        for script, argv, download in ((installer, ["install"], "https"), (setup, [], "install")):
            for tag in ([], ["--release", "v9.9.9"]):
                stderr = StringIO()
                error = HTTPError("https://example.test/missing", 404, "Not Found", None, None)
                with self.subTest(script=script.__name__, tag=tag), \
                        patch.object(script, download, side_effect=error), \
                        patch.object(sys, "argv", [script.__name__, *argv, *tag]), \
                        redirect_stderr(stderr), self.assertRaises(SystemExit) as result:
                    script.main()
                self.assertEqual(result.exception.code, 1)
                self.assertIn("Systems42 checkout", stderr.getvalue())
                self.assertIn(tag[-1] if tag else "latest stable release", stderr.getvalue())


SKILL = ".agents/skills/sys42-capture/SKILL.md"
RETIRED = ".agents/skills/sys42-capture/opening-round.md"
ADDED = "sys42/method/docs/update-test-addition.md"
SECTION = "sys42/spec/wiki/update-test-section/.gitkeep"
CONFIG = "sys42/sys42.yaml"
MANIFEST = "sys42/method/install-manifest.json"


class UpdateBase(unittest.TestCase):
    """Kits built from this checkout ("old" and "new") and projects installed from them."""

    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.temp.cleanup)
        cls.work = Path(cls.temp.name)
        cls.installer = load_script(INSTALLER)
        cls.payload = cls.installer.checkout_payload(ROOT, "v1")
        cls.old = cls.kit("v1")
        cls.new = cls.kit("v2", cls.changes)

    @classmethod
    def changes(cls, files):
        body, mode = files[SKILL]
        files[SKILL] = (body + b"\nChanged in v2.\n", mode)
        del files[RETIRED]
        del files[".claude/skills/sys42-capture/opening-round.md"]
        files[ADDED] = (b"New in v2.\n", 0o644)
        files[SECTION] = (b"", 0o644)
        block, mode = files["AGENTS.md"]
        files["AGENTS.md"] = (block.replace(b"<!-- sys42:end -->", b"Changed in v2.\n<!-- sys42:end -->"), mode)

    @classmethod
    def kit(cls, release, change=None, pin=None):
        k = cls.installer
        files = {n: v for n, v in cls.payload.items() if n != k.MANIFEST}
        if change:
            change(files)
        dashboard = json.loads(files[k.PIN][0])
        if pin:
            dashboard["version"] = pin
            files[k.PIN] = (k.json_bytes(dashboard), 0o644)
        manifest = {"format": 1, "release": release, "dashboard": dashboard,
                    "files": {n: {"sha256": k.sha(d), "owner": k.owner(n), "mode": m}
                              for n, (d, m) in files.items()}}
        files[k.MANIFEST] = (k.json_bytes(manifest), 0o644)
        path = cls.work / f"{release}-{len(list(cls.work.glob('*.zip')))}.zip"
        path.write_bytes(k.make_zip(files))
        return path

    def project(self, kit=None):
        target = Path(tempfile.mkdtemp(prefix="update project ", dir=self.work))
        run("git", "init", "-q", cwd=target)
        for key, value in (("user.name", "Test"), ("user.email", "test@example.test")):
            run("git", "config", key, value, cwd=target)
        run(sys.executable, str(INSTALLER), "install", "--zip", str(kit or self.old), "--target", str(target))
        self.commit(target, "Install Systems42")
        return target

    def commit(self, target, message="Project work"):
        run("git", "add", "-A", cwd=target)
        run("git", "commit", "-q", "--allow-empty", "-m", message, cwd=target)

    def update(self, target, kit=None, *extra, success=True, commit=True):
        """Run update; by default commit local edits first, as update needs a clean tree."""
        if commit:
            self.commit(target)
        return run(sys.executable, str(INSTALLER), "update", "--zip", str(kit or self.new),
                   "--target", str(target), *extra, success=success)

    def head(self, target):
        return run("git", "rev-parse", "HEAD", cwd=target).stdout.strip()

    def snapshot(self, target):
        return {p.relative_to(target).as_posix(): (p.read_bytes(), p.stat().st_mode)
                for p in target.rglob("*") if p.is_file() and ".git" not in p.relative_to(target).parts}

    def same_content(self, target, before):
        """Compare with a snapshot; Git may check text files out with CRLF (core.autocrlf on Windows)."""
        def lf(snapshot):
            return {n: (d.replace(b"\r\n", b"\n"), m) for n, (d, m) in snapshot.items()}
        self.assertEqual(lf(self.snapshot(target)), lf(before))

    def assert_stopped(self, target, *expected, kit=None):
        self.commit(target)
        start, before = self.head(target), self.snapshot(target)
        result = self.update(target, kit, success=False, commit=False)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("nothing was changed", result.stderr)
        for text in expected:
            self.assertIn(text, result.stderr)
        self.assertEqual(self.snapshot(target), before)
        self.assertEqual(self.head(target), start)
        return result



class UpdateTests(UpdateBase):
    """Move an installed kit from the "old" to the "new" kit (FR-064)."""

    def test_update_replaces_adds_removes_and_keeps_project_work(self):
        target = self.project()
        config = (target / CONFIG).read_bytes().replace(b'system_name: "Systems42"', b'system_name: "Foo-Shop"')
        (target / CONFIG).write_bytes(config)
        page = target / "sys42/spec/wiki/goals/GOAL-001-foo.md"
        page.write_bytes(b"# Foo\n")
        custom = target / "sys42/custom/templates/mine.md"
        custom.write_bytes(b"custom\n")
        (target / "AGENTS.md").write_bytes(b"# Ours\r\n\r\n" + (target / "AGENTS.md").read_bytes().replace(b"\n", b"\r\n"))
        result = self.update(target)
        self.assertIn("from v1 to v2", result.stdout)
        self.assertTrue((target / SKILL).read_bytes().endswith(b"Changed in v2.\n"))
        self.assertFalse((target / RETIRED).exists())
        self.assertEqual((target / ADDED).read_bytes(), b"New in v2.\n")
        self.assertTrue((target / SECTION).is_file())
        self.assertEqual((target / CONFIG).read_bytes(), config)
        self.assertEqual(page.read_bytes(), b"# Foo\n")
        self.assertEqual(custom.read_bytes(), b"custom\n")
        agents = (target / "AGENTS.md").read_bytes()
        self.assertTrue(agents.startswith(b"# Ours\r\n\r\n"))
        self.assertIn(b"Changed in v2.\r\n<!-- sys42:end -->", agents)
        with zipfile.ZipFile(self.new) as archive:
            self.assertEqual((target / MANIFEST).read_bytes(), archive.read(MANIFEST))
        before = self.snapshot(target)
        self.assertIn("nothing to update", self.update(target, commit=False).stdout)  # also uncommitted
        self.assertEqual(self.snapshot(target), before)

    def test_update_adds_the_licence_to_a_kit_without_one(self):
        name = "sys42/method/LICENSE"
        target = self.project(self.kit("v1", lambda files: files.pop(name)))
        self.assertFalse((target / name).exists())
        self.update(target)
        self.assertEqual((target / name).read_bytes(), self.payload[name][0])

    def test_conflicts_are_all_listed_and_nothing_is_written(self):
        target = self.project()
        (target / SKILL).write_bytes(b"our edit\n")
        (target / RETIRED).write_bytes(b"our edit\n")
        (target / ADDED).parent.mkdir(parents=True, exist_ok=True)
        (target / ADDED).write_bytes(b"ours\n")
        self.assert_stopped(target, f"{SKILL} (edited locally, changed",
                            f"{RETIRED} (edited locally, removed", f"{ADDED} (exists locally, new")

    def test_local_edits_the_release_leaves_alone_are_kept(self):
        target = self.project()
        kept = target / "sys42/method/docs/GETTING-STARTED.md"
        kept.write_bytes(b"our version\n")
        missing = target / ".agents/skills/sys42-report/SKILL.md"
        missing.unlink()
        self.update(target)
        self.assertEqual(kept.read_bytes(), b"our version\n")
        self.assertFalse(missing.exists())

    def test_dashboard_override_is_kept_unless_reset(self):
        newer = self.kit("v3", pin="9.9.9")
        target = self.project()
        self.update(target, newer)
        self.assertIn(b'dashboard_version: "9.9.9"', (target / CONFIG).read_bytes())

        target = self.project()
        config = (target / CONFIG).read_bytes()
        override = config.replace(b'dashboard_version: "', b'dashboard_version: "1.0.0" # was "', 1)
        (target / CONFIG).write_bytes(override)
        result = self.update(target, newer)
        self.assertIn("Kept your dashboard_version 1.0.0", result.stderr)
        self.assertEqual((target / CONFIG).read_bytes(), override)
        self.update(target, newer, "--reset-dashboard")
        self.assertTrue((target / CONFIG).read_bytes().startswith(config.split(b"dashboard_version")[0]))
        self.assertIn(b'dashboard_version: "9.9.9" # was "', (target / CONFIG).read_bytes())

        target = self.project()
        (target / CONFIG).write_bytes(override)
        result = self.update(target, self.old, "--reset-dashboard")
        self.assertIn("dashboard_version: 1.0.0 ->", result.stderr)
        pin = json.loads((target / "sys42/method/dashboard-release.json").read_text())["version"]
        self.assertEqual((target / CONFIG).read_bytes(),
                         override.replace(b'"1.0.0"', f'"{pin}"'.encode()))

    def test_line_endings_count_for_text_files_only(self):
        target = self.project()
        skill = target / SKILL
        skill.write_bytes(skill.read_bytes().replace(b"\n", b"\r\n"))
        self.update(target)
        self.assertTrue(skill.read_bytes().endswith(b"Changed in v2.\n"))

        image = "sys42/method/docs/sections/systems42-sections.png"
        def change_image(files):
            body, mode = files[image]
            files[image] = (body + b"\0v2", mode)
        newer = self.kit("v4", change_image)
        target = self.project()
        (target / image).write_bytes((target / image).read_bytes().replace(b"\n", b"\r\n"))
        self.assert_stopped(target, f"{image} (edited locally", kit=newer)

    @unittest.skipIf(os.name == "nt", "Windows has no executable bit")
    def test_executable_bit_edit_is_a_conflict(self):
        target = self.project()
        (target / SKILL).chmod(0o755)
        self.assert_stopped(target, f"{SKILL} (edited locally")

    def test_broken_agents_block_and_invalid_baseline_stop(self):
        target = self.project()
        agents = target / "AGENTS.md"
        agents.write_bytes(agents.read_bytes() + agents.read_bytes())
        self.assert_stopped(target, "Invalid Systems42 block")

        target = self.project()
        manifest = json.loads((target / MANIFEST).read_text())
        manifest["files"]["../outside"] = manifest["files"].pop(SKILL)
        (target / MANIFEST).write_text(json.dumps(manifest))
        self.assert_stopped(target, "invalid installed manifest")

        target = self.project()
        (target / "README.md").write_bytes(b"Our project\n")
        manifest = json.loads((target / MANIFEST).read_text())
        manifest["files"]["README.md"] = {"owner": "systems42", "mode": 0o644,
                                          "sha256": hashlib.sha256(b"Our project\n").hexdigest()}
        (target / MANIFEST).write_text(json.dumps(manifest))
        self.assert_stopped(target, "invalid installed manifest", "README.md")

        target = self.project()
        manifest = json.loads((target / MANIFEST).read_text())
        manifest["files"][CONFIG]["owner"] = "systems42"
        (target / MANIFEST).write_text(json.dumps(manifest))
        self.assert_stopped(target, f"unsupported ownership change: {CONFIG}")

    def test_case_only_rename_stops(self):
        def rename(files):
            files[SKILL.replace("SKILL.md", "skill.md")] = files.pop(SKILL)
        self.assert_stopped(self.project(), "case-only rename", kit=self.kit("v5", rename))

    @unittest.skipIf(os.name == "nt", "symlinks need privileges on Windows")
    def test_linked_path_stops(self):
        target = self.project()
        outside = self.work / "outside skill"
        outside.mkdir()
        folder = target / ".agents/skills/sys42-capture"
        for path in folder.iterdir():
            path.rename(outside / path.name)
        folder.rmdir()
        folder.symlink_to(outside, target_is_directory=True)
        self.assert_stopped(target, "linked or blocked path: .agents/skills/sys42-capture")

    def test_retiring_a_whole_folder_removes_it(self):
        folder = "sys42-capture"  # several files in one folder
        def retire(files):
            for name in [n for n in files if f"/skills/{folder}/" in n]:
                del files[name]
        target = self.project()
        result = self.update(target, self.kit("v6", retire))
        self.assertIn("removed", result.stdout)
        self.assertFalse((target / ".agents/skills" / folder).exists())
        self.assertFalse((target / ".claude/skills" / folder).exists())

    def test_same_release_name_with_other_content_still_updates(self):
        def change(files):
            body, mode = files[SKILL]
            files[SKILL] = (body + b"\nSame name, other content.\n", mode)
        target = self.project()
        self.update(target, self.kit("v1", change))
        self.assertTrue((target / SKILL).read_bytes().endswith(b"other content.\n"))

    def test_update_needs_an_installed_kit(self):
        target = Path(tempfile.mkdtemp(dir=self.work))
        run("git", "init", "-q", cwd=target)
        result = self.update(target, success=False, commit=False)
        self.assertIn("no commit yet", result.stderr)
        for key, value in (("user.name", "Test"), ("user.email", "test@example.test")):
            run("git", "config", key, value, cwd=target)
        result = self.update(target, success=False)
        self.assertIn("No installed Starter Kit", result.stderr)

    def test_uncommitted_or_untracked_work_stops(self):
        target = self.project()
        run("git", "config", "status.showUntrackedFiles", "no", cwd=target)
        (target / "notes.txt").write_text("not committed\n")
        before = self.snapshot(target)
        result = self.update(target, success=False, commit=False)
        self.assertIn("uncommitted or untracked", result.stderr)
        self.assertEqual(self.snapshot(target), before)
        self.commit(target)
        (target / "README.md").write_text("edited\n")
        self.assertIn("uncommitted or untracked", self.update(target, success=False, commit=False).stderr)

    def test_ignored_systems42_file_stops(self):
        target = self.project()
        (target / ".git/info/exclude").write_text(".agents/skills/\n")
        self.update(target)  # tracked files that match a rule are fine: Git restores them
        self.assertTrue((target / SKILL).read_bytes().endswith(b"Changed in v2.\n"))
        target = self.project()
        (target / ".git/info/exclude").write_text(".agents/skills/\n")
        run("git", "rm", "-r", "-q", "--cached", ".agents/skills", cwd=target)
        self.assert_stopped(target, f"ignored by Git, so a failed update could not be undone: {SKILL}")
        target = self.project()
        (target / ".git/info/exclude").write_text("*.json\n")
        run("git", "rm", "-q", "--cached", MANIFEST, cwd=target)
        self.assert_stopped(target, f"could not be undone: {MANIFEST}")

    def test_local_dashboard_version_can_be_reset(self):
        target = self.project()
        config = (target / CONFIG).read_bytes()
        local = re.sub(rb'dashboard_version: "[^"]*"', b'dashboard_version: "local"', config, count=1)
        (target / CONFIG).write_bytes(local)
        self.assertIn("Kept your dashboard_version local", self.update(target, self.kit("v7", pin="9.9.9")).stderr)
        self.update(target, self.kit("v8", pin="9.9.8"), "--reset-dashboard")
        self.assertIn(b'dashboard_version: "9.9.8"', (target / CONFIG).read_bytes())

    def test_interrupt_is_undone_by_git(self):
        k = self.installer
        files = k.read_kit(self.new.read_bytes())
        target = self.project().resolve()
        start, before = self.head(target), self.snapshot(target)
        real = Path.write_bytes
        calls = []

        def interrupted(path, data):
            calls.append(path)
            if len(calls) == 2:
                raise KeyboardInterrupt
            return real(path, data)

        with patch.object(Path, "write_bytes", interrupted), self.assertRaises(KeyboardInterrupt):
            k.update(target, files)
        self.assertEqual(self.head(target), start)
        self.same_content(target, before)

    def test_failure_is_undone_by_git(self):
        k = self.installer
        files = k.read_kit(self.new.read_bytes())
        target = self.project().resolve()
        start, before = self.head(target), self.snapshot(target)
        real = Path.write_bytes
        calls = []

        def flaky(path, data):
            calls.append(path)
            if len(calls) == 3:
                raise OSError("disk full")
            return real(path, data)

        with patch.object(Path, "write_bytes", flaky), self.assertRaisesRegex(ValueError, "disk full"):
            k.update(target, files)
        self.assertEqual(len(calls), 3)
        self.assertEqual(self.head(target), start)
        self.same_content(target, before)
        self.assertEqual(run("git", "status", "--porcelain", "--untracked-files=all", cwd=target).stdout, "")


STEP = r'''
import json, pathlib, sys
command, root = sys.argv[1], pathlib.Path(sys.argv[2])
MODE = "%s"
OLD, NEW = "sys42/spec/wiki/issues", "sys42/spec/wiki/archive/questions"
if command == "plan":
    if MODE == "blocked":
        print(json.dumps({"blocked": ["needs a human"]}))
    elif MODE in ("empty", "fail-later"):
        print(json.dumps({}))
    elif MODE == "decide-only":
        print(json.dumps({"decide": ["Check the brand folder"]}))
    else:
        print(json.dumps({"moves": [[OLD, NEW]], "decide": ["Review sys42/custom/templates/README.md"]}))
elif command == "rewrite":
    if MODE in ("fail", "fail-later"):
        sys.exit("rewrite broke")
    for page in (root / NEW).glob("*.md"):
        page.write_text(page.read_text().replace("type: issue", "type: question"))
'''
PAGE = "sys42/spec/wiki/issues/ISS-001-example.md"
MOVED = "sys42/spec/wiki/archive/questions/ISS-001-example.md"
VERSION = "sys42/method/metamodel/metamodel-version.md"


class MigrationTests(UpdateBase):
    """update runs frozen migration steps between metamodel versions (FR-066)."""

    @classmethod
    def versioned(cls, release, version, steps=(), change=None):
        """A kit at an explicit metamodel version with only the given fixture steps."""
        def apply(files):
            body, mode = files[VERSION]
            body = re.sub(rb'(?m)^version:.*$', f'version: "{version}"'.encode(), body, count=1)
            files[VERSION] = (body, mode)
            for name in [n for n in files if n.startswith("sys42/method/migrations/") and n.endswith(".py")]:
                del files[name]
            for name, step_mode in steps:
                files[f"sys42/method/migrations/{name}"] = ((STEP % step_mode).encode(), 0o644)
            if change:
                change(files)
        return cls.kit(release, apply)

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.base = cls.versioned("m0", "0.8")

    def committed_project(self):
        target = self.project(self.base)
        (target / PAGE).write_text("---\ntype: issue\n---\n# Example\n")
        (target / "README.md").write_text("Our project\n")
        self.commit(target, "Add a page")
        return target

    def log(self, target):
        return run("git", "log", "--format=%s", cwd=target).stdout.splitlines()

    def assert_reset(self, target, kit, *expected):
        self.commit(target)
        start, before = self.head(target), self.snapshot(target)
        result = self.update(target, kit, success=False, commit=False)
        self.assertNotEqual(result.returncode, 0)
        for text in expected:
            self.assertIn(text, result.stderr)
        self.assertEqual(self.head(target), start)
        self.same_content(target, before)
        self.assertEqual(run("git", "status", "--porcelain", cwd=target).stdout, "")

    def test_steps_commit_moves_then_rewrites_and_keep_history(self):
        target = self.committed_project()
        result = self.update(target, self.versioned("m1", "9", [("0.8-to-9.py", "move")]))
        self.assertIn("Migrated metamodel 0.8 to 9", result.stderr)
        self.assertIn("To decide: Review sys42/custom/templates/README.md", result.stderr)
        log = self.log(target)
        self.assertEqual(log[:2], ["Migrate: metamodel 0.8 to 9 (rewrite)", "Migrate: metamodel 0.8 to 9 (move)"])
        self.assertIn("type: question", (target / MOVED).read_text())
        self.assertFalse((target / PAGE).exists())
        follow = run("git", "log", "--follow", "--format=%s", "--", MOVED, cwd=target).stdout
        self.assertIn("Add a page", follow)
        message = run("git", "log", "-1", "--format=%B", cwd=target).stdout
        self.assertIn("Review sys42/custom/templates/README.md", message)
        status = run("git", "status", "--porcelain", cwd=target).stdout
        self.assertIn(VERSION, status)  # the file update stays uncommitted
        self.assertIn(b'version: "9"', (target / VERSION).read_bytes())

    def test_empty_step_commits_nothing_and_decision_only_step_commits_its_list(self):
        target = self.committed_project()
        start = self.head(target)
        self.update(target, self.versioned("m2", "9", [("0.8-to-9.py", "empty")]), commit=False)
        self.assertEqual(self.head(target), start)
        self.assertIn(b'version: "9"', (target / VERSION).read_bytes())

        target = self.committed_project()
        self.update(target, self.versioned("m3", "9", [("0.8-to-9.py", "decide-only")]), commit=False)
        self.assertEqual(self.log(target)[0], "Migrate: metamodel 0.8 to 9 (decisions)")
        self.assertIn("Check the brand folder", run("git", "log", "-1", "--format=%B", cwd=target).stdout)

    def test_conflict_stops_before_any_step(self):
        kit = self.versioned("m4", "9", [("0.8-to-9.py", "move")], self.changes)
        target = self.committed_project()
        (target / SKILL).write_bytes(b"our edit\n")
        self.assert_stopped(target, f"conflict: {SKILL}", kit=kit)
        self.assertTrue((target / PAGE).exists())

    def test_failing_blocked_or_colliding_step_resets_to_the_start(self):
        for name, mode, expected in (("m5", "fail", "rewrite broke"), ("m6", "blocked", "needs a human"),
                                     ("m7", "move", "already exists")):
            with self.subTest(mode=name):
                target = self.committed_project()
                if name == "m7":
                    (target / MOVED).parent.mkdir(parents=True)
                    (target / MOVED).write_text("in the way\n")
                    run("git", "add", "-A", cwd=target)
                    run("git", "commit", "-q", "-m", "Block the move", cwd=target)
                kit = self.versioned(name, "9", [("0.8-to-9.py", mode)])
                self.assert_reset(target, kit, expected, "reset to commit")

    def test_second_step_failing_resets_the_whole_chain(self):
        target = self.committed_project()
        kit = self.versioned("m8", "10", [("0.8-to-9.py", "move"), ("9-to-10.py", "fail-later")])
        self.assert_reset(target, kit, "rewrite broke")
        self.assertTrue((target / PAGE).exists())

    def test_missing_chain_or_edited_version_file_stops(self):
        target = self.committed_project()
        self.assert_stopped(target, "no migration path from metamodel 0.8 to 9", kit=self.versioned("m10", "9"))
        target = self.committed_project()
        (target / VERSION).write_bytes((target / VERSION).read_bytes() + b"\nlocal note\n")
        run("git", "commit", "-q", "-am", "Edit the version file", cwd=target)
        kit = self.versioned("m11", "9", [("0.8-to-9.py", "move")])
        self.assert_stopped(target, f"conflict: {VERSION}", kit=kit)

    def test_ignored_files_in_a_moved_folder_stop_and_reset(self):
        target = self.committed_project()
        (target / ".git/info/exclude").write_text("*.tmp\n")
        (target / "sys42/spec/wiki/issues/scratch.tmp").write_text("ignored work\n")
        self.assert_reset(target, self.versioned("m13", "9", [("0.8-to-9.py", "move")]), "ignored files")
        self.assertTrue((target / "sys42/spec/wiki/issues/scratch.tmp").exists())

    def test_os_metadata_files_do_not_stop_a_step(self):
        target = self.committed_project()
        self.assertIn(".DS_Store", (target / ".gitignore").read_text())
        for folder in ("sys42/spec", "sys42/spec/wiki/issues"):
            (target / folder / ".DS_Store").write_bytes(b"\0\0\0\1Bud1")
        self.update(target, self.versioned("m17", "9", [("0.8-to-9.py", "move")]))
        self.assertIn("type: question", (target / MOVED).read_text())
        self.assertEqual(self.log(target)[0], "Migrate: metamodel 0.8 to 9 (rewrite)")

    def test_steps_may_not_name_method_folders_or_start_twice(self):
        k = self.installer
        for name in ("sys42/method", ".agents/skills", ".claude/skills/x", "AGENTS.md", ".git/config"):
            with self.subTest(name=name), self.assertRaises(ValueError):
                k.project_path(name)
        target = self.committed_project()
        kit = self.versioned("m16", "9", [("0.8-to-9.py", "move"), ("0.8-to-10.py", "move")])
        self.assert_stopped(target, "two migration steps start at metamodel 0.8", kit=kit)

    def test_shipped_steps_form_a_chain_from_0_8_to_the_current_version(self):
        k = self.installer
        current = k.metamodel_version((ROOT / VERSION).read_bytes())
        steps = {}
        for path in (ROOT / "sys42/method/migrations").glob("*.py"):
            match = k.STEP_NAME.fullmatch(path.name)
            self.assertTrue(match, path.name)
            self.assertNotIn(match[1], steps, f"two steps start at metamodel {match[1]}")
            steps[match[1]] = match[2]
        version = "0.8"
        while version != current:
            self.assertIn(version, steps, f"no step from metamodel {version}")
            version = steps.pop(version)
        self.assertEqual(steps, {}, "steps outside the chain")


LAYOUT_STEP = ROOT / "sys42/method/migrations/0.8-to-9.py"
ORIGINAL = b"# Meeting notes\n\nWe need a booking calendar.\n"


class LayoutMigrationTests(unittest.TestCase):
    """The step 0.8-to-9 and `install.py migrate` move raw/ to inbox/ and archive/ (DR-054, RDM-003)."""

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.work = Path(self.temp.name)

    def git(self, target, *args):
        return run("git", *args, cwd=target).stdout

    def write(self, target, name, text):
        path = target / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text if isinstance(text, bytes) else text.encode())

    def project(self, assets=b""):
        """A project in the 0.8 layout, with every kind of file the step meets."""
        target = self.work / "legacy project"
        target.mkdir()
        run("git", "init", "-q", cwd=target)
        for key, value in (("user.name", "Test"), ("user.email", "test@example.test")):
            run("git", "config", key, value, cwd=target)
        digest = hashlib.sha256(ORIGINAL).hexdigest()
        files = {
            "sys42/spec/raw/.gitkeep": b"",
            "sys42/spec/raw/assets/.gitkeep": b"",
            "sys42/spec/raw/pending.md": "A pending source naming raw/ in its text.\n",
            "sys42/spec/raw/topic/first.md": "A pending source in a topic folder.\n",
            "sys42/spec/raw/captured/meeting.md": ORIGINAL,
            "sys42/spec/raw/sources/SRC-001-meeting.md":
                f"---\nid: SRC-001\norigin: raw/captured/meeting.md\nsha256: {digest}\n"
                'captured-pages: ["[[GOAL-001-booking]]"]\n---\n\n# Meeting\n\nOne line.\n',
            "sys42/spec/raw/sources/SRC-002-quoted.md":
                '---\nid: SRC-002\norigin: "sys42/spec/raw/captured/meeting.md"\n---\n\n# Quoted\n',
            "sys42/spec/wiki/goals/GOAL-001-booking.md":
                '---\nsources: ["[[raw/sources/SRC-001-meeting]]"]\n---\n\n'
                "See [[sys42/spec/raw/sources/SRC-002-quoted|the record]] and "
                "[the original](../../raw/captured/meeting.md).\n",
            "sys42/spec/wiki/domain-terms/DT-001-inbox.md":
                "Before 0.9 the inbox was `sys42/spec/raw/`.\n",
            "sys42/spec/wiki/functional-requirements/FR-001-book.md":
                '---\nsources: ["[[raw/sources/SRC-001-meeting]]"]\ndelivery: implemented\n---\n\n# Book\n',
            "sys42/spec/wiki/decisions/DR-001-raw.md":
                '---\nsources: ["[[raw/sources/SRC-001-meeting]]"]\n---\n\nSources live in `raw/sources/`.\n',
            "sys42/spec/index.md":
                "- [SRC-001](raw/sources/SRC-001-meeting.md) — Meeting. Origin: `raw/captured/meeting.md`.\n",
            "sys42/custom/conventions.md": "Never cite a file in `sys42/spec/raw/`.\n",
        }
        if assets:
            files["sys42/spec/raw/assets/logo.svg"] = assets
        for name, text in files.items():
            self.write(target, name, text)
        self.git(target, "add", "-A")
        self.git(target, "commit", "-q", "-m", "Project in the 0.8 layout")
        return target

    def migrate(self, target, success=True):
        return run(sys.executable, str(INSTALLER), "migrate", "--target", str(target), success=success)

    def snapshot(self, target):
        return {p.relative_to(target).as_posix(): p.read_bytes()
                for p in target.rglob("*") if p.is_file() and ".git" not in p.relative_to(target).parts}

    def test_migrate_moves_rewrites_and_reports(self):
        target = self.project()
        result = self.migrate(target)
        spec = target / "sys42/spec"
        log = self.git(target, "log", "--format=%s").splitlines()
        self.assertEqual(log[:2], ["Migrate: metamodel 0.8 to 9 (rewrite)", "Migrate: metamodel 0.8 to 9 (move)"])
        self.assertEqual(self.git(target, "status", "--porcelain"), "")
        self.assertFalse((spec / "raw").exists())
        self.assertTrue((spec / "inbox/pending.md").is_file())
        self.assertTrue((spec / "inbox/topic/first.md").is_file())
        self.assertFalse((spec / "inbox/assets").exists())
        self.assertEqual((spec / "archive/captured/meeting.md").read_bytes(), ORIGINAL)
        record = (spec / "archive/sources/SRC-001-meeting.md").read_text()
        self.assertIn("origin: archive/captured/meeting.md", record)
        origin = re.search(r"(?m)^origin: (.+)$", record)[1]
        self.assertEqual(hashlib.sha256((spec / origin).read_bytes()).hexdigest(),
                         re.search(r"(?m)^sha256: (\w+)$", record)[1])
        self.assertIn('origin: "sys42/spec/archive/captured/meeting.md"',
                      (spec / "archive/sources/SRC-002-quoted.md").read_text())
        goal = (spec / "wiki/goals/GOAL-001-booking.md").read_text()
        self.assertIn('["[[SRC-001-meeting]]"]', goal)
        self.assertIn("[[SRC-002-quoted|the record]]", goal)
        self.assertIn("](../../archive/captured/meeting.md)", goal)
        index = (spec / "index.md").read_text()
        self.assertIn("](archive/sources/SRC-001-meeting.md)", index)
        self.assertIn("Origin: `archive/captured/meeting.md`", index)
        self.assertIn("[[raw/sources/SRC-001-meeting]]", (spec / "wiki/decisions/DR-001-raw.md").read_text())
        self.assertEqual((spec / "inbox/pending.md").read_text(), "A pending source naming raw/ in its text.\n")
        follow = self.git(target, "log", "--follow", "--format=%s", "--", "sys42/spec/archive/captured/meeting.md")
        self.assertIn("Project in the 0.8 layout", follow)
        for expected in ("DT-001-inbox.md: still names raw/", "FR-001-book.md: has an implementation claim",
                         "sys42/custom/conventions.md: names raw/"):
            self.assertIn(expected, result.stderr)
            self.assertIn(expected, self.git(target, "log", "-1", "--format=%B"))
        self.assertNotIn("DR-001", result.stderr)

        head = self.git(target, "rev-parse", "HEAD")
        again = self.migrate(target)
        self.assertIn("nothing to migrate", again.stdout)
        self.assertEqual(self.git(target, "rev-parse", "HEAD"), head)

    def test_assets_with_files_move_to_the_archive_and_are_reported(self):
        target = self.project(assets=b"<svg/>\n")
        result = self.migrate(target)
        self.assertEqual((target / "sys42/spec/archive/assets/logo.svg").read_bytes(), b"<svg/>\n")
        self.assertIn("moved to sys42/spec/archive/assets/", result.stderr)

    def test_os_metadata_files_do_not_stop_the_migration(self):
        target = self.project()
        self.write(target, ".gitignore", ".DS_Store\nThumbs.db\n")
        self.git(target, "add", "-A")
        self.git(target, "commit", "-q", "-m", "Ignore OS files")
        for name in ("sys42/spec/.DS_Store", "sys42/spec/raw/.DS_Store", "sys42/spec/raw/captured/.DS_Store",
                     "sys42/spec/raw/sources/Thumbs.db", "sys42/spec/raw/topic/Thumbs.db"):
            self.write(target, name, b"\0\0\0\1Bud1")
        self.migrate(target)
        self.assertFalse((target / "sys42/spec/raw").exists())
        self.assertFalse((target / "sys42/spec/.DS_Store").exists())
        self.assertTrue((target / "sys42/spec/inbox/pending.md").is_file())
        self.assertEqual(self.git(target, "status", "--porcelain"), "")

    def test_uncommitted_ignored_or_mixed_stop_without_a_change(self):
        cases = {
            "uncommitted": ("or move uncommitted files in sys42/spec/raw/ to a folder outside the project",
                            lambda t: self.write(t, "sys42/spec/raw/new.md", "not committed\n")),
            "ignored": ("ignored files under sys42/spec/",
                        lambda t: (self.write(t, ".git/info/exclude", "*.tmp\n"),
                                   self.write(t, "sys42/spec/wiki/goals/scratch.tmp", "ignored\n"))),
            "mixed": ("raw/ and also inbox/ or archive/",
                      lambda t: (self.write(t, "sys42/spec/inbox/.gitkeep", ""),
                                 self.git(t, "add", "-A"), self.git(t, "commit", "-q", "-m", "inbox"))),
        }
        for name, (message, prepare) in cases.items():
            with self.subTest(name):
                target = self.project()
                prepare(target)
                head, before = self.git(target, "rev-parse", "HEAD"), self.snapshot(target)
                result = self.migrate(target, success=False)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(message, result.stderr)
                self.assertEqual(self.git(target, "rev-parse", "HEAD"), head)
                self.assertEqual(self.snapshot(target), before)
                self.temp.cleanup()
                self.work.mkdir()

    def test_a_linked_wiki_folder_stops_before_the_first_step(self):
        """Git could not restore files outside the repository after a failure."""
        target = self.project()
        outside = self.work / "shared wiki"
        shutil.move(target / "sys42/spec/wiki", outside)
        (target / "sys42/spec/wiki").symlink_to(outside, target_is_directory=True)
        self.git(target, "add", "-A")
        self.git(target, "commit", "-q", "-m", "Link the wiki")
        head, before = self.git(target, "rev-parse", "HEAD"), self.snapshot(outside.parent / "shared wiki")
        result = self.migrate(target, success=False)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(self.snapshot(outside), before)
        self.assertIn("sys42/spec/wiki is a link", result.stderr)
        self.assertEqual(self.git(target, "rev-parse", "HEAD"), head)

    def test_update_from_rc3_runs_the_step(self):
        """FR-066: the release that ships the step verifies it on a project installed from the preceding one."""
        if run("git", "rev-parse", "-q", "--verify", "v0.1.0-rc.3^{commit}", success=False).returncode:
            self.skipTest("tag v0.1.0-rc.3 is not in this clone")
        if LAYOUT_STEP.relative_to(ROOT).as_posix() not in run("git", "ls-files", cwd=ROOT).stdout:
            self.skipTest("the step is not tracked yet; update builds its kit from tracked files")
        old = self.work / "rc3"
        run("git", "clone", "-q", "--shared", "--no-checkout", str(ROOT), str(old))
        run("git", "checkout", "-q", "v0.1.0-rc.3", cwd=old)
        target = self.work / "installed"
        target.mkdir()
        run("git", "init", "-q", cwd=target)
        for key, value in (("user.name", "Test"), ("user.email", "test@example.test")):
            run("git", "config", key, value, cwd=target)
        run(sys.executable, str(old / "sys42/method/scripts/install.py"), "install",
            "--source", str(old), "--target", str(target))
        self.write(target, "sys42/spec/raw/pending.md", "Pending.\n")
        self.write(target, "sys42/spec/raw/captured/meeting.md", ORIGINAL)
        self.write(target, "sys42/spec/raw/sources/SRC-001-meeting.md",
                   f"---\nid: SRC-001\norigin: raw/captured/meeting.md\nsha256: {hashlib.sha256(ORIGINAL).hexdigest()}\n---\n")
        self.git(target, "add", "-A")
        self.git(target, "commit", "-q", "-m", "Installed from rc.3, with sources")
        result = run(sys.executable, str(INSTALLER), "update", "--source", str(ROOT), "--target", str(target))
        self.assertIn("Migrated metamodel 0.8 to 9", result.stderr)
        self.assertIn("Migrated metamodel 9 to 10", result.stderr)
        spec = target / "sys42/spec"
        self.assertEqual((spec / "archive/captured/meeting.md").read_bytes(), ORIGINAL)
        self.assertIn("origin: archive/captured/meeting.md", (spec / "archive/sources/SRC-001-meeting.md").read_text())
        self.assertTrue((spec / "inbox/pending.md").is_file())
        self.assertFalse((spec / "raw").exists())
        self.assertIn(b'version: "10"', (target / VERSION).read_bytes())
        self.assertEqual(self.git(target, "log", "--format=%s").splitlines()[:2],
                         ["Migrate: metamodel 0.8 to 9 (rewrite)", "Migrate: metamodel 0.8 to 9 (move)"])


SCOPE_STEP = ROOT / "sys42/method/migrations/9-to-10.py"
FR = "sys42/spec/wiki/functional-requirements/"


def use_case(extra="", field="scope-building-block", body="Text.\n", eol="\n"):
    text = (f"---\nid: FR-001\ntype: functional-requirement\nstereotype: use-case\nlevel: sea\n"
            f'primary-actor: "[[STK-001-x]]"\n{field}: "[[CTX-001-shop]]"  # whole\n{extra}---\n\n{body}')
    return text.replace("\n", eol).encode()


class ScopeMigrationTests(unittest.TestCase):
    """The step 9-to-10 renames scope-building-block: to use-case-scope: (FR-068)."""

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.work = Path(self.temp.name)

    def write(self, target, files):
        for name, data in files.items():
            path = target / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data if isinstance(data, bytes) else data.encode())

    def commit(self, target, message):
        run("git", "add", "-A", cwd=target)
        run("git", "commit", "-q", "-m", message, cwd=target)

    def git_project(self, files):
        target = self.work / "project at 9"
        target.mkdir()
        run("git", "init", "-q", cwd=target)
        for key, value in (("user.name", "Test"), ("user.email", "test@example.test")):
            run("git", "config", key, value, cwd=target)
        self.write(target, {"sys42/spec/inbox/.gitkeep": "", "sys42/spec/archive/sources/.gitkeep": "", **files})
        self.commit(target, "Project at metamodel 9")
        return target

    def step(self, command, target):
        return run(sys.executable, "-I", str(SCOPE_STEP), command, str(target)).stdout

    def migrate(self, target, success=True):
        return run(sys.executable, str(INSTALLER), "migrate", "--target", str(target), success=success)

    def test_the_step_renames_only_the_field_of_a_use_case(self):
        target = self.work / "files"
        kept = {
            FR + "FR-010-both.md": use_case('use-case-scope: "[[BB-001-x]]"\n'),
            FR + "FR-011-twice.md": use_case('scope-building-block: "[[BB-001-x]]"\n'),
            FR + "FR-012-own-stereotype.md": use_case().replace(b"use-case", b"use-case-light"),
            FR + "FR-013-no-frontmatter.md": b"scope-building-block: in a text\n",
            FR + "FR-014-latin.md": "scope-building-block: \u00fc".encode("latin-1"),
            "sys42/spec/wiki/decisions/DR-001-scope.md": "We chose `scope-building-block:`.\n",
            "sys42/custom/templates/README.md": "Set `scope-building-block:`.\n",
            "sys42/spec/wiki/domain-terms/DT-001-x.md": "See [[DT-010-scope-building-block]].\n",
        }
        mention = "Set scope-building-block: first.\n---\nscope-building-block: again\n"
        self.write(target, {
            FR + "UC-001-order.md": use_case("delivery: implemented\n"),
            FR + "FR-002-crlf.md": use_case(eol="\r\n"),
            FR + "FR-003-body.md": use_case(body=mention),
            FR + "FR-004-block.md": use_case().replace(b': "[[CTX-001-shop]]"  # whole', b':\n  - "[[CTX-001-shop]]"'),
            **kept})
        decide = "\n".join(json.loads(self.step("plan", target))["decide"])
        self.step("rewrite", target)

        def page(name):
            return (target / FR / name).read_bytes()
        self.assertEqual(page("UC-001-order.md"), use_case("delivery: implemented\n", "use-case-scope"))
        self.assertEqual(page("FR-002-crlf.md"), use_case(field="use-case-scope", eol="\r\n"))
        self.assertEqual(page("FR-003-body.md"), use_case(field="use-case-scope", body=mention))
        self.assertIn(b'use-case-scope:\n  - "[[CTX-001-shop]]"', page("FR-004-block.md"))
        for name, data in kept.items():
            self.assertEqual((target / name).read_bytes(), data if isinstance(data, bytes) else data.encode(), name)
        for expected in ("UC-001-order.md: has an implementation claim", "FR-003-body.md: still names",
                         "FR-010-both.md: scope-building-block: was not renamed",
                         "FR-011-twice.md: scope-building-block: was not renamed",
                         "FR-012-own-stereotype.md: scope-building-block: was not renamed",
                         "FR-013-no-frontmatter.md: still names", "FR-014-latin.md: not UTF-8",
                         "sys42/custom/templates/README.md: names scope-building-block"):
            self.assertIn(expected, decide)
        for name in ("DR-001", "DT-001", "FR-002", "FR-004"):
            self.assertNotIn(name, decide)

        before = {p: p.read_bytes() for p in target.rglob("*") if p.is_file()}
        self.step("rewrite", target)
        self.assertEqual({p: p.read_bytes() for p in target.rglob("*") if p.is_file()}, before)

    def test_migrate_a_project_without_a_kit_once(self):
        target = self.git_project({FR + "FR-001-order.md": use_case()})
        result = self.migrate(target)
        self.assertIn("Migrated metamodel 9 to 10", result.stderr)
        self.assertEqual((target / FR / "FR-001-order.md").read_bytes(), use_case(field="use-case-scope"))
        log = run("git", "log", "--format=%s", cwd=target).stdout.splitlines()
        self.assertEqual(log, ["Migrate: metamodel 9 to 10 (rewrite)", "Project at metamodel 9"])
        self.assertIn("nothing to migrate", self.migrate(target).stdout)
        self.assertEqual(run("git", "log", "--format=%s", cwd=target).stdout.splitlines(), log)
        self.assertEqual(run("git", "status", "--porcelain", cwd=target).stdout, "")

    def test_quoted_keys_are_renamed(self):
        quoted = {'"': use_case().replace(b"scope-building-block:", b'"scope-building-block":')
                                 .replace(b"stereotype:", b'"stereotype":'),
                  "'": use_case().replace(b"scope-building-block:", b"'scope-building-block' :")}
        target = self.git_project({FR + "FR-001-double.md": quoted['"'], FR + "FR-002-single.md": quoted["'"]})
        self.migrate(target)
        for name, mark in (("FR-001-double.md", '"'), ("FR-002-single.md", "'")):
            self.assertEqual((target / FR / name).read_bytes(),
                             quoted[mark].replace(b"scope-building-block", b"use-case-scope"))
        self.assertIn("nothing to migrate", self.migrate(target).stdout)

    def test_a_linked_wiki_folder_stops_the_step(self):
        """Git could not restore files outside the repository after a failure."""
        outside = self.work / "shared wiki"
        self.write(outside, {"functional-requirements/FR-001-order.md": use_case()})
        target = self.git_project({})
        (target / "sys42/spec/wiki").symlink_to(outside, target_is_directory=True)
        self.commit(target, "Link the wiki")
        result = self.migrate(target, success=False)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("sys42/spec/wiki is a link", result.stderr)
        self.step("rewrite", target)
        self.assertEqual((outside / "functional-requirements/FR-001-order.md").read_bytes(), use_case())

    def test_migrate_without_use_cases_has_nothing_to_do(self):
        target = self.git_project({FR + "FR-001-story.md": "---\ntype: functional-requirement\nstereotype: agile\n---\n"})
        self.assertIn("nothing to migrate", self.migrate(target).stdout)

    def test_migrate_refuses_a_project_with_an_installed_kit(self):
        target = self.git_project({FR + "FR-001-order.md": use_case(), "sys42/method/install-manifest.json": "{}"})
        result = self.migrate(target, success=False)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("run update", result.stderr)
        self.assertEqual((target / FR / "FR-001-order.md").read_bytes(), use_case())

    def test_migrate_stops_when_a_page_has_both_fields(self):
        target = self.git_project({FR + "FR-001-both.md": use_case('use-case-scope: "[[BB-001-x]]"\n'),
                                   FR + "FR-002-order.md": use_case()})
        result = self.migrate(target, success=False)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("FR-001-both.md", result.stderr)
        self.assertEqual((target / FR / "FR-002-order.md").read_bytes(), use_case())

    def test_update_from_v0_8_0_runs_the_step(self):
        """FR-066: the release that ships the step verifies it on a project installed from the preceding one."""
        if run("git", "rev-parse", "-q", "--verify", "v0.8.0^{commit}", success=False).returncode:
            self.skipTest("tag v0.8.0 is not in this clone")
        old = self.work / "v0.8.0"
        run("git", "clone", "-q", "--shared", "--no-checkout", str(ROOT), str(old))
        run("git", "checkout", "-q", "v0.8.0", cwd=old)
        target = self.work / "installed"
        target.mkdir()
        run("git", "init", "-q", cwd=target)
        for key, value in (("user.name", "Test"), ("user.email", "test@example.test")):
            run("git", "config", key, value, cwd=target)
        run(sys.executable, str(old / "sys42/method/scripts/install.py"), "install",
            "--source", str(old), "--target", str(target))
        self.write(target, {FR + "FR-001-order.md": use_case()})
        self.commit(target, "Installed from v0.8.0, with a use case")
        result = run(sys.executable, str(INSTALLER), "update", "--source", str(ROOT), "--target", str(target))
        self.assertIn("Migrated metamodel 9 to 10", result.stderr)
        self.assertNotIn("0.8 to 9", result.stderr)
        self.assertEqual((target / FR / "FR-001-order.md").read_bytes(), use_case(field="use-case-scope"))
        self.assertIn(b'version: "10"', (target / VERSION).read_bytes())
        self.assertTrue((target / "sys42/method/metamodel/relations/relation.use-case-scope.md").is_file())
        self.assertFalse((target / "sys42/method/metamodel/relations/relation.scope-building-block.md").exists())
        self.assertEqual(run("git", "log", "-1", "--format=%s", cwd=target).stdout.strip(),
                         "Migrate: metamodel 9 to 10 (rewrite)")


if __name__ == "__main__":
    unittest.main()
