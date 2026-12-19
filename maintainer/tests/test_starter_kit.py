"""Exercise release assembly and install against disposable Git repositories."""
import hashlib
import importlib.util
import json
from contextlib import redirect_stderr
from io import StringIO
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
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


if __name__ == "__main__":
    unittest.main()
