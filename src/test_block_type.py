import unittest

from block_type import BlockType, block_to_block_type


class TestBlockToBlockType(unittest.TestCase):
    def test_heading_levels_one_through_six(self):
        self.assertEqual(block_to_block_type("# Title"), BlockType.HEADING)
        self.assertEqual(block_to_block_type("###### Tiny"), BlockType.HEADING)

    def test_heading_requires_space_after_hashes(self):
        self.assertEqual(block_to_block_type("#NoSpace"), BlockType.PARAGRAPH)

    def test_heading_requires_text_after_space(self):
        self.assertEqual(block_to_block_type("# "), BlockType.PARAGRAPH)

    def test_heading_multiline_is_paragraph(self):
        self.assertEqual(
            block_to_block_type("# Title\nMore"),
            BlockType.PARAGRAPH,
        )

    def test_heading_seven_hashes_is_paragraph(self):
        self.assertEqual(
            block_to_block_type("####### too many"),
            BlockType.PARAGRAPH,
        )

    def test_code_block_empty_body(self):
        block = "```\n```"
        self.assertEqual(block_to_block_type(block), BlockType.CODE)

    def test_code_block_with_body(self):
        block = "```\nprint('hi')\n```"
        self.assertEqual(block_to_block_type(block), BlockType.CODE)

    def test_code_block_must_start_with_fence_and_newline(self):
        self.assertEqual(block_to_block_type("```python\nx\n```"), BlockType.PARAGRAPH)

    def test_quote_single_line_with_space(self):
        self.assertEqual(block_to_block_type("> quoted"), BlockType.QUOTE)

    def test_quote_single_line_without_space_after_gt(self):
        self.assertEqual(block_to_block_type(">quoted"), BlockType.QUOTE)

    def test_quote_multiline(self):
        block = "> line one\n> line two"
        self.assertEqual(block_to_block_type(block), BlockType.QUOTE)

    def test_quote_missing_gt_on_one_line_is_paragraph(self):
        self.assertEqual(
            block_to_block_type("> a\nnot quoted"),
            BlockType.PARAGRAPH,
        )

    def test_unordered_list_single_item(self):
        self.assertEqual(block_to_block_type("- item"), BlockType.UNORDERED_LIST)

    def test_unordered_list_multiple_items(self):
        block = "- first\n- second\n- third"
        self.assertEqual(block_to_block_type(block), BlockType.UNORDERED_LIST)

    def test_unordered_list_requires_space_after_dash(self):
        self.assertEqual(block_to_block_type("-no space"), BlockType.PARAGRAPH)

    def test_ordered_list_valid(self):
        block = "1. first\n2. second\n3. third"
        self.assertEqual(block_to_block_type(block), BlockType.ORDERED_LIST)

    def test_ordered_list_single_line(self):
        self.assertEqual(block_to_block_type("1. only"), BlockType.ORDERED_LIST)

    def test_ordered_list_must_start_at_one(self):
        block = "2. wrong\n3. still wrong"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_ordered_list_must_increment_by_one(self):
        block = "1. ok\n3. skip two"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_ordered_list_requires_dot_and_space(self):
        self.assertEqual(block_to_block_type("1.first"), BlockType.PARAGRAPH)

    def test_plain_paragraph(self):
        self.assertEqual(
            block_to_block_type("Just some words."),
            BlockType.PARAGRAPH,
        )

    def test_inline_markdown_still_paragraph(self):
        self.assertEqual(
            block_to_block_type("Text with **bold** and _italic_."),
            BlockType.PARAGRAPH,
        )

    def test_empty_string_is_paragraph(self):
        self.assertEqual(block_to_block_type(""), BlockType.PARAGRAPH)

    def test_code_checked_before_quote(self):
        block = "```\n\n> fake quote line\n```"
        self.assertEqual(block_to_block_type(block), BlockType.CODE)


if __name__ == "__main__":
    unittest.main()
