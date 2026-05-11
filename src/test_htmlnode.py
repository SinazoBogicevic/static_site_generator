import unittest

from htmlnode import HTMLNode, LeafNode, ParentNode


class TestHTMLNode(unittest.TestCase):
    def test_props_to_html_multiple_attributes(self):
        node = HTMLNode(
            tag="a",
            value="Google",
            props={"href": "https://www.google.com", "target": "_blank"},
        )
        self.assertEqual(
            node.props_to_html(),
            ' href="https://www.google.com" target="_blank"',
        )

    def test_props_to_html_none_returns_empty_string(self):
        node = HTMLNode(tag="p", value="Hello")
        self.assertEqual(node.props_to_html(), "")

    def test_props_to_html_empty_dict_returns_empty_string(self):
        node = HTMLNode(tag="div", props={})
        self.assertEqual(node.props_to_html(), "")

    def test_props_to_html_single_attribute_has_leading_space(self):
        node = HTMLNode(tag="a", props={"href": "https://example.com"})
        self.assertEqual(node.props_to_html(), ' href="https://example.com"')


class TestLeafNode(unittest.TestCase):
    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_anchor_with_props(self):
        node = LeafNode("a", "Click me!", {"href": "https://www.google.com"})
        self.assertEqual(
            node.to_html(),
            '<a href="https://www.google.com">Click me!</a>',
        )

    def test_leaf_to_html_raw_text_when_tag_none(self):
        node = LeafNode(None, "plain text")
        self.assertEqual(node.to_html(), "plain text")

    def test_leaf_raises_value_error_when_value_none(self):
        node = LeafNode("p", None)
        with self.assertRaises(ValueError):
            node.to_html()


class TestParentNode(unittest.TestCase):
    def test_parent_to_html_single_leaf_child(self):
        node = ParentNode("p", [LeafNode(None, "Hello, world!")])
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_parent_to_html_nested(self):
        inner = ParentNode(
            "p",
            [
                LeafNode(None, "Intro "),
                LeafNode("b", "bold"),
                LeafNode(None, " outro."),
            ],
        )
        self.assertEqual(
            inner.to_html(),
            "<p>Intro <b>bold</b> outro.</p>",
        )

    def test_parent_raises_when_tag_missing(self):
        node = ParentNode(None, [])
        with self.assertRaises(ValueError) as ctx:
            node.to_html()
        self.assertEqual(str(ctx.exception), "Parent node must have a tag")

    def test_parent_raises_when_children_missing(self):
        node = ParentNode("div", [])
        node.children = None
        with self.assertRaises(ValueError) as ctx:
            node.to_html()
        self.assertEqual(str(ctx.exception), "Parent node must have a children list")


if __name__ == "__main__":
    unittest.main()
