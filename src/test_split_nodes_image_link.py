import unittest

from split_nodes_image_link import split_nodes_image, split_nodes_link
from textnode import TextNode, TextType


class TestSplitNodesImage(unittest.TestCase):
    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) "
            "and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode(
                    "second image",
                    TextType.IMAGE,
                    "https://i.imgur.com/3elNhQu.png",
                ),
            ],
            new_nodes,
        )

    def test_split_images_single_at_start(self):
        node = TextNode(
            "![cover](https://example.com/c.png)after",
            TextType.TEXT,
        )
        self.assertListEqual(
            [
                TextNode("cover", TextType.IMAGE, "https://example.com/c.png"),
                TextNode("after", TextType.TEXT),
            ],
            split_nodes_image([node]),
        )

    def test_split_images_single_at_end(self):
        node = TextNode(
            "before ![tail](https://example.com/t.jpg)",
            TextType.TEXT,
        )
        self.assertListEqual(
            [
                TextNode("before ", TextType.TEXT),
                TextNode("tail", TextType.IMAGE, "https://example.com/t.jpg"),
            ],
            split_nodes_image([node]),
        )

    def test_split_images_empty_alt(self):
        node = TextNode("x ![](https://x.dev/i.png) y", TextType.TEXT)
        self.assertListEqual(
            [
                TextNode("x ", TextType.TEXT),
                TextNode("", TextType.IMAGE, "https://x.dev/i.png"),
                TextNode(" y", TextType.TEXT),
            ],
            split_nodes_image([node]),
        )

    def test_split_images_no_images_returns_single_text_node(self):
        node = TextNode("just words [link](https://a.com)", TextType.TEXT)
        self.assertListEqual(
            [node],
            split_nodes_image([node]),
        )

    def test_split_images_non_text_passthrough(self):
        inner = TextNode("![x](https://y)", TextType.BOLD)
        text = TextNode("pre ![i](https://u) post", TextType.TEXT)
        self.assertListEqual(
            [
                TextNode("pre ", TextType.TEXT),
                TextNode("i", TextType.IMAGE, "https://u"),
                TextNode(" post", TextType.TEXT),
                inner,
            ],
            split_nodes_image([text, inner]),
        )

    def test_split_images_does_not_touch_markdown_links(self):
        node = TextNode(
            "See [docs](https://docs.example) for ![pic](https://i.png)",
            TextType.TEXT,
        )
        self.assertListEqual(
            [
                TextNode("See [docs](https://docs.example) for ", TextType.TEXT),
                TextNode("pic", TextType.IMAGE, "https://i.png"),
            ],
            split_nodes_image([node]),
        )


class TestSplitNodesLink(unittest.TestCase):
    def test_split_links_example(self):
        node = TextNode(
            "This is text with a link [to boot dev](https://www.boot.dev) "
            "and [to youtube](https://www.youtube.com/@bootdotdev)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("This is text with a link ", TextType.TEXT),
                TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
                TextNode(" and ", TextType.TEXT),
                TextNode(
                    "to youtube",
                    TextType.LINK,
                    "https://www.youtube.com/@bootdotdev",
                ),
            ],
            new_nodes,
        )

    def test_split_links_single_at_start(self):
        node = TextNode("[home](https://x.com)tail", TextType.TEXT)
        self.assertListEqual(
            [
                TextNode("home", TextType.LINK, "https://x.com"),
                TextNode("tail", TextType.TEXT),
            ],
            split_nodes_link([node]),
        )

    def test_split_links_empty_anchor(self):
        node = TextNode("x [](https://empty.dev) y", TextType.TEXT)
        self.assertListEqual(
            [
                TextNode("x ", TextType.TEXT),
                TextNode("", TextType.LINK, "https://empty.dev"),
                TextNode(" y", TextType.TEXT),
            ],
            split_nodes_link([node]),
        )

    def test_split_links_does_not_match_image_syntax(self):
        node = TextNode(
            "pic ![alt](https://img) then [ok](https://link)",
            TextType.TEXT,
        )
        self.assertListEqual(
            [
                TextNode("pic ![alt](https://img) then ", TextType.TEXT),
                TextNode("ok", TextType.LINK, "https://link"),
            ],
            split_nodes_link([node]),
        )

    def test_split_links_no_links_returns_single_text_node(self):
        node = TextNode("no brackets here", TextType.TEXT)
        self.assertListEqual([node], split_nodes_link([node]))

    def test_split_links_non_text_passthrough(self):
        bold = TextNode("[not split](https://x)", TextType.BOLD)
        text = TextNode("a [b](https://c)", TextType.TEXT)
        self.assertListEqual(
            [
                TextNode("a ", TextType.TEXT),
                TextNode("b", TextType.LINK, "https://c"),
                bold,
            ],
            split_nodes_link([text, bold]),
        )

    def test_split_links_adjacent(self):
        node = TextNode("[a](https://a)[b](https://b)", TextType.TEXT)
        self.assertListEqual(
            [
                TextNode("a", TextType.LINK, "https://a"),
                TextNode("b", TextType.LINK, "https://b"),
            ],
            split_nodes_link([node]),
        )


class TestSplitImageThenLink(unittest.TestCase):
    def test_pipeline_image_then_link_on_remaining_text(self):
        raw = TextNode(
            "Hi ![i](https://img) click [l](https://lnk)",
            TextType.TEXT,
        )
        after_images = split_nodes_image([raw])
        after_links = split_nodes_link(after_images)
        self.assertListEqual(
            [
                TextNode("Hi ", TextType.TEXT),
                TextNode("i", TextType.IMAGE, "https://img"),
                TextNode(" click ", TextType.TEXT),
                TextNode("l", TextType.LINK, "https://lnk"),
            ],
            after_links,
        )


if __name__ == "__main__":
    unittest.main()
