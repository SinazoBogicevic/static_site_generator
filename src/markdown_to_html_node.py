import re

from block_type import BlockType, block_to_block_type
from htmlnode import LeafNode, ParentNode
from markdown_blocks import markdown_to_blocks
from split_nodes_delimiter import split_nodes_delimiter
from split_nodes_image_link import split_nodes_image, split_nodes_link
from text_node_to_html_node import text_node_to_html_node
from textnode import TextNode, TextType


def _normalize_inline_whitespace(text):
    return " ".join(text.split())


def text_to_children(text):
    normalized = _normalize_inline_whitespace(text)
    nodes = [TextNode(normalized, TextType.TEXT)]
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
    return [text_node_to_html_node(n) for n in nodes]


def _strip_code_fence(block):
    return block[len("```\n") : -len("```")]


def _code_block_to_html_node(block):
    body = _strip_code_fence(block)
    code_leaf = LeafNode("code", body)
    return ParentNode("pre", [code_leaf])


def _heading_block_to_html_node(block):
    m = re.fullmatch(r"(#{1,6}) (.+)", block)
    hashes, inner = m.group(1), m.group(2)
    tag = f"h{len(hashes)}"
    return ParentNode(tag, text_to_children(inner))


def _paragraph_block_to_html_node(block):
    return ParentNode("p", text_to_children(block))


def _quote_line_body(line):
    rest = line[1:]
    if rest.startswith(" "):
        rest = rest[1:]
    return rest


def _quote_block_to_html_node(block):
    pieces = [_quote_line_body(line) for line in block.split("\n")]
    merged = _normalize_inline_whitespace("\n".join(pieces))
    return ParentNode("blockquote", text_to_children(merged))


def _unordered_list_block_to_html_node(block):
    items = []
    for line in block.split("\n"):
        content = line[2:]
        items.append(ParentNode("li", text_to_children(content)))
    return ParentNode("ul", items)


def _ordered_list_block_to_html_node(block):
    items = []
    for line in block.split("\n"):
        m = re.match(r"^\d+\. (.*)$", line)
        content = m.group(1)
        items.append(ParentNode("li", text_to_children(content)))
    return ParentNode("ol", items)


def _block_to_html_node(block):
    kind = block_to_block_type(block)
    if kind == BlockType.CODE:
        return _code_block_to_html_node(block)
    if kind == BlockType.QUOTE:
        return _quote_block_to_html_node(block)
    if kind == BlockType.UNORDERED_LIST:
        return _unordered_list_block_to_html_node(block)
    if kind == BlockType.ORDERED_LIST:
        return _ordered_list_block_to_html_node(block)
    if kind == BlockType.HEADING:
        return _heading_block_to_html_node(block)
    return _paragraph_block_to_html_node(block)


def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    children = [_block_to_html_node(block) for block in blocks]
    return ParentNode("div", children)
