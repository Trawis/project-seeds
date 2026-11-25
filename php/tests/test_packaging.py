import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]


class PackagingTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "pack"
        shutil.copytree(ROOT, self.root, ignore=shutil.ignore_patterns(".git", "dist", "__pycache__"))

    def build(self, *args):
        return subprocess.run(
            [sys.executable, str(self.root / "tools/build-release.py"), *args],
            capture_output=True, text=True,
        )

    def test_core_pack(self):
        private = self.root / 'templates/vanilla/var'
        private.mkdir(parents=True, exist_ok=True)
        (private / 'app.sqlite').write_bytes(b'private test fixture')
        for args in ((), ("--modules", "none")):
            with self.subTest(args=args):
                result = self.build(*args)
                self.assertEqual(result.returncode, 0, result.stderr)
                archive = Path(result.stdout.strip())
                version = (self.root / "VERSION").read_text().strip()
                self.assertEqual(archive.name, f"php-seed-v{version}-core.zip")
                self.assertEqual(archive.with_suffix(".zip.sha256").read_text().split()[0],
                                 hashlib.sha256(archive.read_bytes()).hexdigest())
                with zipfile.ZipFile(archive) as pack:
                    self.assertIsNone(pack.testzip())
                    self.assertIn("auth/Password.php", pack.namelist())
                    self.assertIn("templates/vanilla/setup.php", pack.namelist())
                    self.assertIn("templates/vanilla/public/index.php", pack.namelist())
                    self.assertIn("templates/laravel/README.md", pack.namelist())
                    self.assertIn("docs/INSTALLER-CONTRACT.md", pack.namelist())
                    self.assertFalse(any("/var/" in name or "/vendor/" in name for name in pack.namelist()))
                    self.assertFalse(any(name.startswith(("modules/", "installer/")) for name in pack.namelist()))
                    manifest = json.loads(pack.read("modules.json"))
                    self.assertEqual(manifest["version"], version)
                    self.assertEqual(pack.read("VERSION").decode().strip(), version)
                    self.assertEqual(manifest["modules"], [])
                    self.assertEqual(manifest["composer"], {})

    def test_version_is_not_published_combined_release(self):
        # PHP Seed 0.1.0 was published with the optional modules included and is
        # immutable; the separated core pack must never reuse that version.
        version = (ROOT / "VERSION").read_text().strip()
        self.assertRegex(version, r"^\d+\.\d+\.\d+$")
        self.assertNotEqual(version, "0.1.0")

    def test_plugin_selection_is_rejected(self):
        result = self.build("--modules", "smtp,pwa")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("project-plugins", result.stderr)
        self.assertFalse((self.root / "dist").exists())


if __name__ == "__main__":
    unittest.main()
