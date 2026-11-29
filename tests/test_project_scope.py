import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class ProjectScopeTests(unittest.TestCase):
    def test_readme_declares_no_implementation(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8").lower()
        self.assertIn("concept only", readme)
        self.assertIn("no tool implementation", readme)
        self.assertIn("no application installation or runtime launch command", readme)

    def test_no_executable_python_tool_is_advertised_as_implemented(self):
        python_files = [
            path
            for path in ROOT.rglob("*.py")
            if ".git" not in path.parts
            and "__pycache__" not in path.parts
            and "tests" not in path.relative_to(ROOT).parts
        ]
        self.assertEqual(python_files, [])
        self.assertTrue((ROOT / "LICENSE").is_file())


if __name__ == "__main__":
    unittest.main()
