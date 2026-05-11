import unittest

from extract_title import extract_title


class TestExtractTitle(unittest.TestCase):
    def test_basic_heading(self):
        self.assertEqual(extract_title("# Hello"), "Hello")

    def test_strips_heading_marker_and_padding(self):
        md = "  #   Tolkien Fan Club  \n\nMore text."
        self.assertEqual(extract_title(md), "Tolkien Fan Club")

    def test_first_h1_wins(self):
        md = "# First\n\n## Second section\n\n# Ignored second top-level"
        self.assertEqual(extract_title(md), "First")

    def test_skips_lower_headings(self):
        md = "## Not this\n### Neither\n# Actual Title"
        self.assertEqual(extract_title(md), "Actual Title")

    def test_raises_when_missing_h1(self):
        with self.assertRaises(ValueError):
            extract_title("No heading here.\n\n## Only h2")

    def test_raises_when_empty_document(self):
        with self.assertRaises(ValueError):
            extract_title("")


if __name__ == "__main__":
    unittest.main()
