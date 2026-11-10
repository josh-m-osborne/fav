"""Formula/fav.rb and homebrew.yml, as the spec's section 5 lists them."""
import os
import re
import unittest

from tests.helpers import ROOT, source_tree_only


def read(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as fh:
        return fh.read()


@source_tree_only
class FormulaTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = read("Formula", "fav.rb")

    def test_shape(self):
        for line in ("class Fav < Formula", "  include Language::Python::Virtualenv",
                     '  homepage "https://github.com/powerful-user/fav"', '  license "MIT"',
                     '  depends_on "python@3.14"', "    virtualenv_install_with_resources"):
            self.assertIn(line + "\n", self.text)
        self.assertNotIn("resource ", self.text)

    def test_sdist(self):
        url = re.search(r'^  url "(.+)"$', self.text, re.M)
        self.assertIsNotNone(url)
        self.assertRegex(url.group(1),
                         r"^https://files\.pythonhosted\.org/packages/[0-9a-f]{2}/[0-9a-f]{2}/[0-9a-f]{60}/"
                         r"fav-0\.1\.0a1\.tar\.gz$")
        self.assertRegex(self.text, r'(?m)^  sha256 "[0-9a-f]{64}"$')

    def test_test_block(self):
        block = self.text[self.text.index("  test do\n"):]
        self.assertIn("--version", block)
        self.assertIn("bookmarks list --json", block)
        self.assertIn("X_CONFIG", block)


@source_tree_only
class HomebrewWorkflowTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = read(".github", "workflows", "homebrew.yml")

    def test_triggers(self):
        self.assertEqual(self.text.count("- Formula/fav.rb\n"), 2)
        self.assertEqual(self.text.count("- .github/workflows/homebrew.yml\n"), 2)
        self.assertIn("cron:", self.text)
        self.assertIn("workflow_dispatch:", self.text)

    def test_steps(self):
        self.assertIn("os: [macos-latest, ubuntu-latest]", self.text)
        self.assertIn("uses: Homebrew/actions/setup-homebrew@e99025eb970cfa124b8284a35463d87426917478", self.text)
        steps = ["brew tap-new --no-git powerful-user/fav-ci", "brew style powerful-user/fav-ci/fav",
                 "brew install --build-from-source powerful-user/fav-ci/fav",
                 "brew audit --strict powerful-user/fav-ci/fav", "brew test powerful-user/fav-ci/fav"]
        positions = [self.text.index(step) for step in steps]
        self.assertEqual(positions, sorted(positions))


if __name__ == "__main__":
    unittest.main()
