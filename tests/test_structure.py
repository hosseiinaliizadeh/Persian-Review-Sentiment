import ast
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class StructureTests(unittest.TestCase):
    def test_python_syntax(self):
        ast.parse((ROOT / 'app.py').read_text(encoding="utf-8"))

    def test_documentation(self):
        text = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("## English", text)
        self.assertIn("## فارسی", text)
        self.assertTrue((ROOT / "docs/README.md").is_file())

    def test_no_local_secrets(self):
        self.assertFalse((ROOT / ".env").exists() and not (ROOT / ".gitignore").read_text().splitlines().count(".env"))
