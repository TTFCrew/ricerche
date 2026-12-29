import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import readme_index as ri  # noqa: E402

README = """# Ricerche

## Indice

| Data | Ricerca | File | Stato |
|---|---|---|---|
| 2026-12-29 | Prima | [file](ricerche/2026-12-29-prima.md) | Ok |
"""


def make_repo(files, readme=README):
    root = Path(tempfile.mkdtemp())
    (root / "ricerche").mkdir()
    (root / "README.md").write_text(readme, encoding="utf-8")
    for name, body in files.items():
        (root / "ricerche" / name).write_text(body, encoding="utf-8")
    return root


class CheckTests(unittest.TestCase):
    def test_ok_when_all_listed(self):
        root = make_repo({"2026-12-29-prima.md": "# Prima\n"})
        self.assertEqual(ri.check(root), [])

    def test_missing_file_reported(self):
        root = make_repo({"2026-12-29-prima.md": "# Prima\n", "2026-12-30-seconda.md": "# Seconda\n"})
        problems = ri.check(root)
        self.assertEqual(len(problems), 1)
        self.assertIn("2026-12-30-seconda.md", problems[0])

    def test_dangling_link_reported(self):
        root = make_repo({})
        problems = ri.check(root)
        self.assertEqual(len(problems), 1)
        self.assertIn("2026-12-29-prima.md", problems[0])

    def test_files_not_matching_pattern_ignored(self):
        root = make_repo({"2026-12-29-prima.md": "# Prima\n", "appunti.md": "x"})
        self.assertEqual(ri.check(root), [])


class FixTests(unittest.TestCase):
    def test_adds_row_with_h1_title(self):
        root = make_repo({"2026-12-29-prima.md": "# Prima\n", "2026-12-30-seconda.md": "# La seconda\n"})
        self.assertTrue(ri.fix(root))
        text = (root / "README.md").read_text(encoding="utf-8")
        self.assertIn("| 2026-12-30 | La seconda | [file](ricerche/2026-12-30-seconda.md) | Da rivedere |", text)
        self.assertEqual(ri.check(root), [])

    def test_title_from_front_matter(self):
        body = "---\ntitle: Con front matter\n---\n\n# Altro\n"
        root = make_repo({"2026-12-29-prima.md": "# Prima\n", "2026-12-31-fm.md": body})
        ri.fix(root)
        self.assertIn("| 2026-12-31 | Con front matter |", (root / "README.md").read_text(encoding="utf-8"))

    def test_title_fallback_to_slug(self):
        root = make_repo({"2026-12-29-prima.md": "# Prima\n", "2026-12-31-senza-titolo.md": "testo\n"})
        ri.fix(root)
        self.assertIn("| 2026-12-31 | senza titolo |", (root / "README.md").read_text(encoding="utf-8"))

    def test_idempotent_and_keeps_existing_rows(self):
        root = make_repo({"2026-12-29-prima.md": "# Prima\n", "2026-12-30-seconda.md": "# Seconda\n"})
        ri.fix(root)
        first = (root / "README.md").read_text(encoding="utf-8")
        self.assertFalse(ri.fix(root))
        self.assertEqual(first, (root / "README.md").read_text(encoding="utf-8"))
        self.assertIn("| 2026-12-29 | Prima | [file](ricerche/2026-12-29-prima.md) | Ok |", first)

    def test_new_rows_sorted_by_date_then_name(self):
        root = make_repo({
            "2026-12-29-prima.md": "# Prima\n",
            "2027-01-02-c.md": "# C\n",
            "2027-01-01-b.md": "# B\n",
            "2027-01-01-a.md": "# A\n",
        })
        ri.fix(root)
        text = (root / "README.md").read_text(encoding="utf-8")
        order = [text.index(n) for n in ("2027-01-01-a.md", "2027-01-01-b.md", "2027-01-02-c.md")]
        self.assertEqual(order, sorted(order))

    def test_pipe_in_title_escaped(self):
        root = make_repo({"2026-12-29-prima.md": "# Prima\n", "2026-12-30-x.md": "# A | B\n"})
        ri.fix(root)
        self.assertIn("| A \\| B |", (root / "README.md").read_text(encoding="utf-8"))

    def test_fails_without_table(self):
        root = make_repo({"2026-12-30-x.md": "# X\n"}, readme="# Niente tabella\n")
        with self.assertRaises(ValueError):
            ri.fix(root)


if __name__ == "__main__":
    unittest.main()
