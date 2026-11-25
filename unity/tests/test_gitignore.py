"""Validate the source-control overlay without requiring Unity."""
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

OVERLAY = Path(__file__).resolve().parents[1] / "templates" / "common" / ".gitignore"


class GitIgnoreTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        subprocess.run(["git", "init", "-q", str(self.root)], check=True)
        shutil.copyfile(OVERLAY, self.root / ".gitignore")
        (self.root / "empty-excludes").touch()

    def ignored(self, path):
        result = subprocess.run(
            ["git", "-c", "core.excludesFile=empty-excludes", "check-ignore",
             "--no-index", "--", path],
            cwd=self.root, capture_output=True, text=True, timeout=10,
        )
        self.assertIn(result.returncode, (0, 1), result.stderr)
        return result.returncode == 0

    def test_generated_and_private_files(self):
        for path in ("Library/PackageCache/cache.json", "Temp/test",
                     "Obj/project", "Builds/Game.exe", "Logs/editor.log",
                     "UserSettings/EditorUserSettings.asset", "MemoryCaptures/data",
                     "Game.sln", "Game.csproj", "Unity_lic.ulf", "activation.alf"):
            with self.subTest(path=path):
                self.assertTrue(self.ignored(path))

    def test_source_and_lockfiles(self):
        for path in ("Assets/Scenes/Main.unity", "Assets/Scenes/Main.unity.meta",
                     "Assets/Scripts/Main.cs", "Assets/Scripts/Main.cs.meta",
                     "Assets/Library/Asset.asset", "Packages/manifest.json",
                     "Packages/packages-lock.json", "ProjectSettings/ProjectVersion.txt"):
            with self.subTest(path=path):
                self.assertFalse(self.ignored(path))


if __name__ == "__main__":
    unittest.main()
