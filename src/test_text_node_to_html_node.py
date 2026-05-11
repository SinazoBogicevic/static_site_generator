import unittest

from text_node_to_html_node import text_node_to_html_node
from textnode import TextNode, TextType


class TestTextNodeToHtmlNode(unittest.TestCase):
    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

    def test_bold(self):
        html_node = text_node_to_html_node(TextNode("bold words", TextType.BOLD))
        self.assertEqual(html_node.tag, "b")
        self.assertEqual(html_node.value, "bold words")
        self.assertIsNone(html_node.props)

    def test_italic(self):
        html_node = text_node_to_html_node(TextNode("slant", TextType.ITALIC))
        self.assertEqual(html_node.tag, "i")
        self.assertEqual(html_node.value, "slant")

    def test_code(self):
        html_node = text_node_to_html_node(TextNode("x = 1", TextType.CODE))
        self.assertEqual(html_node.tag, "code")
        self.assertEqual(html_node.value, "x = 1")

    def test_link(self):
        html_node = text_node_to_html_node(
            TextNode("Click me", TextType.LINK, "https://example.com"),
        )
        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.value, "Click me")
        self.assertEqual(html_node.props, {"href": "https://example.com"})

    def test_image(self):
        html_node = text_node_to_html_node(
            TextNode("Photo of a cat", TextType.IMAGE, "https://example.com/cat.png"),
        )
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, "")
        self.assertEqual(
            html_node.props,
            {"src": "https://example.com/cat.png", "alt": "Photo of a cat"},
        )

    def test_unsupported_text_type_raises(self):
        fake_type = object()
        node = TextNode("x", fake_type)
        with self.assertRaises(ValueError):
            text_node_to_html_node(node)


if __name__ == "__main__":
    unittest.main()
