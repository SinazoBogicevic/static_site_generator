import unittest

from extract_markdown import extract_markdown_images, extract_markdown_links


class TestExtractMarkdownImages(unittest.TestCase):
    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)",
        )
        self.assertListEqual(
            [("image", "https://i.imgur.com/zjjcJKZ.png")],
            matches,
        )

    def test_extract_markdown_images_multiple(self):
        text = (
            "This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif) "
            "and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
        )
        self.assertListEqual(
            [
                ("rick roll", "https://i.imgur.com/aKaOqIh.gif"),
                ("obi wan", "https://i.imgur.com/fJRm4Vk.jpeg"),
            ],
            extract_markdown_images(text),
        )

    def test_extract_markdown_images_empty_alt(self):
        matches = extract_markdown_images("![](https://example.com/x.png)")
        self.assertListEqual([("", "https://example.com/x.png")], matches)


class TestExtractMarkdownLinks(unittest.TestCase):
    def test_extract_markdown_links_single(self):
        text = "Go [here](https://example.com/path) now"
        self.assertListEqual(
            [("here", "https://example.com/path")],
            extract_markdown_links(text),
        )

    def test_extract_markdown_links_multiple(self):
        text = (
            "This is text with a link [to boot dev](https://www.boot.dev) "
            "and [to youtube](https://www.youtube.com/@bootdotdev)"
        )
        self.assertListEqual(
            [
                ("to boot dev", "https://www.boot.dev"),
                ("to youtube", "https://www.youtube.com/@bootdotdev"),
            ],
            extract_markdown_links(text),
        )

    def test_extract_markdown_links_does_not_match_images(self):
        text = "![not a link](https://img.example/a.png) but [is link](https://x.com)"
        self.assertListEqual(
            [("is link", "https://x.com")],
            extract_markdown_links(text),
        )

    def test_extract_markdown_links_empty_anchor(self):
        matches = extract_markdown_links("[](https://empty-anchor.dev)")
        self.assertListEqual([("", "https://empty-anchor.dev")], matches)

    def test_no_matches_returns_empty_lists(self):
        self.assertEqual([], extract_markdown_images("no images"))
        self.assertEqual([], extract_markdown_links("no links"))


if __name__ == "__main__":
    unittest.main()
