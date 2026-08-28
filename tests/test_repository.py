import tempfile
import unittest
from pathlib import Path

from devslm.repository import select_context


class RepositorySelectionTests(unittest.TestCase):
    def test_selects_relevant_file_and_ignores_dependencies(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "UserService.java").write_text("class UserService { // NullPointerException user.getName() }")
            ignored = root / "node_modules"
            ignored.mkdir()
            (ignored / "noise.js").write_text("NullPointerException " * 100)

            files, context = select_context(directory, "NullPointerException UserService")

            self.assertIn("UserService.java", files)
            self.assertNotIn("node_modules/noise.js", files)
            self.assertIn("FILE: UserService.java", context)

    def test_context_respects_character_budget(self):
        with tempfile.TemporaryDirectory() as directory:
            Path(directory, "large.py").write_text("failure " * 1000)
            _, context = select_context(directory, "failure", max_chars=100)
            self.assertLessEqual(len(context), 120)


if __name__ == "__main__":
    unittest.main()

