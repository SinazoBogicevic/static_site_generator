import unittest

from split_nodes_delimiter import split_nodes_delimiter
from textnode import TextNode, TextType


class TestSplitNodesDelimiter(unittest.TestCase):
    def test_code_with_backticks(self):
        node = TextNode("This is text with a `code block` word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        self.assertEqual(
            new_nodes,
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" word", TextType.TEXT),
            ],
        )

    def test_bold_with_double_asterisks(self):
        node = TextNode(
            "This is text with a **bolded phrase** in the middle",
            TextType.TEXT,
        )
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertEqual(
            new_nodes,
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("bolded phrase", TextType.BOLD),
                TextNode(" in the middle", TextType.TEXT),
            ],
        )

    def test_italic_with_underscores(self):
        node = TextNode("Normal _italic_ normal", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "_", TextType.ITALIC)
        self.assertEqual(
            new_nodes,
            [
                TextNode("Normal ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
                TextNode(" normal", TextType.TEXT),
            ],
        )

    def test_multiple_bold_segments(self):
        node = TextNode("**one** between **two** tails", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertEqual(
            new_nodes,
            [
                TextNode("", TextType.TEXT),
                TextNode("one", TextType.BOLD),
                TextNode(" between ", TextType.TEXT),
                TextNode("two", TextType.BOLD),
                TextNode(" tails", TextType.TEXT),
            ],
        )

    def test_no_delimiter_entire_string_stays_text(self):
        node = TextNode("nothing special here", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertEqual(new_nodes, [TextNode("nothing special here", TextType.TEXT)])

    def test_non_text_nodes_pass_through_unchanged(self):
        plain = TextNode("intro ", TextType.TEXT)
        bold = TextNode("already bold", TextType.BOLD)
        nodes = split_nodes_delimiter([plain, bold], "**", TextType.BOLD)
        self.assertEqual(
            nodes,
            [
                TextNode("intro ", TextType.TEXT),
                TextNode("already bold", TextType.BOLD),
            ],
        )

    def test_split_preserves_non_text_after_processing_text(self):
        plain = TextNode("a **b** c", TextType.TEXT)
        bold = TextNode("skip me", TextType.BOLD)
        nodes = split_nodes_delimiter([plain, bold], "**", TextType.BOLD)
        self.assertEqual(
            nodes,
            [
                TextNode("a ", TextType.TEXT),
                TextNode("b", TextType.BOLD),
                TextNode(" c", TextType.TEXT),
                TextNode("skip me", TextType.BOLD),
            ],
        )

    def test_unclosed_delimiter_raises(self):
        node = TextNode("bad **not closed", TextType.TEXT)
        with self.assertRaises(ValueError) as ctx:
            split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertIn("closing delimiter", str(ctx.exception))

    def test_chained_delimiter_processing_code_then_bold(self):
        start = TextNode("plain `code` and **bold** end", TextType.TEXT)
        after_code = split_nodes_delimiter([start], "`", TextType.CODE)
        after_bold = split_nodes_delimiter(after_code, "**", TextType.BOLD)
        self.assertEqual(
            after_bold,
            [
                TextNode("plain ", TextType.TEXT),
                TextNode("code", TextType.CODE),
                TextNode(" and ", TextType.TEXT),
                TextNode("bold", TextType.BOLD),
                TextNode(" end", TextType.TEXT),
            ],
        )


if __name__ == "__main__":
    unittest.main()
