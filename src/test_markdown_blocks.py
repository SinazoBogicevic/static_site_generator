import unittest

from markdown_blocks import markdown_to_blocks


class TestMarkdownToBlocks(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_heading_example_three_blocks(self):
        md = """# This is a heading

This is a paragraph of text. It has some **bold** and _italic_ words inside of it.

- This is the first list item in a list block
- This is a list item
- This is another list item"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(len(blocks), 3)
        self.assertEqual(blocks[0], "# This is a heading")
        self.assertTrue(blocks[1].startswith("This is a paragraph"))
        self.assertTrue(blocks[2].startswith("- This is the first"))

    def test_single_paragraph_no_blank_lines(self):
        md = "Only one block\nstill same block"
        self.assertEqual(markdown_to_blocks(md), ["Only one block\nstill same block"])

    def test_empty_document_returns_empty_list(self):
        self.assertEqual(markdown_to_blocks(""), [])
        self.assertEqual(markdown_to_blocks("   \n\n  \n"), [])

    def test_excessive_newlines_drop_empty_blocks(self):
        md = "first\n\n\n\nsecond"
        self.assertEqual(markdown_to_blocks(md), ["first", "second"])

    def test_strips_whitespace_around_blocks(self):
        md = "  \naaa\n  \n\n \t\nbbb\n "
        self.assertEqual(markdown_to_blocks(md), ["aaa", "bbb"])


if __name__ == "__main__":
    unittest.main()
