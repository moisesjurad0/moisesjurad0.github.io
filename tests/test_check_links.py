"""The link checker, exercised on small fixture trees (no mocks)."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import check_links  # noqa: E402


def tree(files):
    base = Path(tempfile.mkdtemp())
    for name, text in files.items():
        p = base / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
    return base


class CheckLinks(unittest.TestCase):
    def test_a_clean_tree_has_no_problems(self):
        root = tree({
            "README.md": "# Title\n\nSee [guide](docs/guide.md#setup-steps) and ![logo](docs/logo.svg).\n",
            "docs/guide.md": "# Guide\n\n## Setup steps\n\nBack to [top](../README.md#title).\n",
            "docs/logo.svg": "<svg/>",
        })
        self.assertEqual(check_links.check(root), [])

    def test_broken_link_anchor_and_image_are_each_reported(self):
        root = tree({
            "README.md": (
                "# Title\n\n[gone](docs/missing.md)\n\n[bad anchor](docs/guide.md#nope)\n\n"
                "![no image](docs/none.png)\n\n[self](#nowhere)\n"
            ),
            "docs/guide.md": "# Guide\n",
        })
        problems = "\n".join(check_links.check(root))
        for needle in ("docs/missing.md", "#nope", "docs/none.png", "#nowhere"):
            self.assertIn(needle, problems)

    def test_html_href_src_and_ids(self):
        root = tree({
            "index.html": '<a href="a.html#sec">ok</a><img src="img/x.png"><a href="b.html">x</a>',
            "a.html": '<h2 id="sec">s</h2>',
            "img/x.png": "x",
        })
        problems = check_links.check(root)
        self.assertEqual(len(problems), 1)
        self.assertIn("b.html", problems[0])

    def test_external_links_and_code_blocks_are_ignored(self):
        root = tree({
            "README.md": "# T\n\n[web](https://example.com/x) [mail](mailto:a@b.c)\n\n```\n[not](a/link.md)\n```\n\nUse `[x](y.md)`.\n",
        })
        self.assertEqual(check_links.check(root), [])

    def test_cli_exit_code_is_1_on_a_broken_tree_and_0_on_this_repo(self):
        bad = tree({"README.md": "[x](nope.md)\n"})
        run = lambda r: subprocess.run(  # noqa: E731
            [sys.executable, "-I", str(ROOT / "tools" / "check_links.py"), str(r)],
            capture_output=True, text=True)
        broken, real = run(bad), run(ROOT)
        self.assertEqual(broken.returncode, 1, broken.stdout)
        self.assertIn("nope.md", broken.stdout)
        self.assertEqual(real.returncode, 0, real.stdout)


if __name__ == "__main__":
    unittest.main()
