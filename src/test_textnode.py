import unittest

from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_eq_explicit_none_url_matches_default(self):
        node = TextNode("same", TextType.TEXT)
        node2 = TextNode("same", TextType.TEXT, None)
        self.assertEqual(node, node2)

    def test_not_equal_different_text(self):
        a = TextNode("hello", TextType.TEXT)
        b = TextNode("goodbye", TextType.TEXT)
        self.assertNotEqual(a, b)

    def test_not_equal_different_text_type(self):
        a = TextNode("same words", TextType.BOLD)
        b = TextNode("same words", TextType.ITALIC)
        self.assertNotEqual(a, b)

    def test_not_equal_different_url(self):
        a = TextNode("click", TextType.LINK, "https://a.example")
        b = TextNode("click", TextType.LINK, "https://b.example")
        self.assertNotEqual(a, b)

    def test_not_equal_one_url_none(self):
        with_url = TextNode("pic", TextType.IMAGE, "https://x/img.png")
        without_url = TextNode("pic", TextType.IMAGE, None)
        self.assertNotEqual(with_url, without_url)


if __name__ == "__main__":
    unittest.main()
