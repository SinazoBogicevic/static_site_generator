from textnode import TextNode, TextType


def split_nodes_delimiter(old_nodes, delimiter, text_type):
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue

        parts = old_node.text.split(delimiter)
        if len(parts) % 2 == 0:
            raise ValueError(
                "Invalid markdown: closing delimiter "
                f"{delimiter!r} not found for text {old_node.text!r}"
            )

        for i, part in enumerate(parts):
            segment_type = TextType.TEXT if i % 2 == 0 else text_type
            new_nodes.append(TextNode(part, segment_type))

    return new_nodes
