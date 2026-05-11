from htmlnode import LeafNode
from textnode import TextType


def text_node_to_html_node(text_node):
    tt = text_node.text_type
    if tt == TextType.TEXT:
        return LeafNode(None, text_node.text)
    if tt == TextType.BOLD:
        return LeafNode("b", text_node.text)
    if tt == TextType.ITALIC:
        return LeafNode("i", text_node.text)
    if tt == TextType.CODE:
        return LeafNode("code", text_node.text)
    if tt == TextType.LINK:
        return LeafNode("a", text_node.text, {"href": text_node.url})
    if tt == TextType.IMAGE:
        return LeafNode(
            "img",
            "",
            {"src": text_node.url, "alt": text_node.text},
        )
    raise ValueError(f"Unsupported text type: {text_node.text_type!r}")
