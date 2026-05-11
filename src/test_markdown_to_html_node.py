import unittest

from markdown_to_html_node import markdown_to_html_node


class TestMarkdownToHtmlNode(unittest.TestCase):
    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p>"
            "<p>This is another paragraph with <i>italic</i> text and "
            "<code>code</code> here</p></div>",
        )

    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\n"
            "the **same** even with inline stuff\n"
            "</code></pre></div>",
        )

    def test_heading_and_paragraph(self):
        md = "## Sub **bold**\n\nPlain para."
        html = markdown_to_html_node(md).to_html()
        self.assertEqual(
            html,
            "<div><h2>Sub <b>bold</b></h2><p>Plain para.</p></div>",
        )

    def test_unordered_list(self):
        md = "- **one**\n- two"
        html = markdown_to_html_node(md).to_html()
        self.assertEqual(
            html,
            "<div><ul><li><b>one</b></li><li>two</li></ul></div>",
        )

    def test_ordered_list(self):
        md = "1. first\n2. second"
        html = markdown_to_html_node(md).to_html()
        self.assertEqual(
            html,
            "<div><ol><li>first</li><li>second</li></ol></div>",
        )

    def test_blockquote(self):
        md = "> Line **one**\n> Line two"
        html = markdown_to_html_node(md).to_html()
        self.assertEqual(
            html,
            "<div><blockquote>Line <b>one</b> Line two</blockquote></div>",
        )

    def test_link_in_paragraph(self):
        md = "Go [here](https://x.com) now."
        html = markdown_to_html_node(md).to_html()
        self.assertEqual(
            html,
            '<div><p>Go <a href="https://x.com">here</a> now.</p></div>',
        )


if __name__ == "__main__":
    unittest.main()
