from extract_markdown import MARKDOWN_IMAGE_PATTERN, MARKDOWN_LINK_PATTERN
from textnode import TextNode, TextType


def _split_nodes_on_pattern(old_nodes, pattern, segment_text_type):
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue

        text = old_node.text
        matches = list(pattern.finditer(text))
        if not matches:
            new_nodes.append(TextNode(text, TextType.TEXT))
            continue

        pos = 0
        for m in matches:
            start, end = m.span()
            inner, url = m.group(1), m.group(2)
            if start > pos:
                new_nodes.append(TextNode(text[pos:start], TextType.TEXT))
            new_nodes.append(TextNode(inner, segment_text_type, url))
            pos = end

        if pos < len(text):
            new_nodes.append(TextNode(text[pos:], TextType.TEXT))

    return new_nodes


def split_nodes_image(old_nodes):
    return _split_nodes_on_pattern(old_nodes, MARKDOWN_IMAGE_PATTERN, TextType.IMAGE)


def split_nodes_link(old_nodes):
    return _split_nodes_on_pattern(old_nodes, MARKDOWN_LINK_PATTERN, TextType.LINK)
