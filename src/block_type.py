import re
from enum import Enum


class BlockType(Enum):
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"
    PARAGRAPH = "paragraph"


def _is_code_block(block):
    return block.startswith("```\n") and block.endswith("```") and len(block) >= 7


def _is_quote_block(block):
    if not block:
        return False
    for line in block.split("\n"):
        if not line.startswith(">"):
            return False
    return True


def _is_unordered_list_block(block):
    if not block:
        return False
    for line in block.split("\n"):
        if not line.startswith("- "):
            return False
    return True


def _is_ordered_list_block(block):
    if not block:
        return False
    expected = 1
    for line in block.split("\n"):
        m = re.match(r"^(\d+)\. (.*)$", line)
        if not m:
            return False
        n = int(m.group(1))
        if n != expected:
            return False
        expected += 1
    return True


def _is_heading_block(block):
    if "\n" in block:
        return False
    return re.fullmatch(r"#{1,6} .+", block) is not None


def block_to_block_type(block):
    if _is_code_block(block):
        return BlockType.CODE
    if _is_quote_block(block):
        return BlockType.QUOTE
    if _is_unordered_list_block(block):
        return BlockType.UNORDERED_LIST
    if _is_ordered_list_block(block):
        return BlockType.ORDERED_LIST
    if _is_heading_block(block):
        return BlockType.HEADING
    return BlockType.PARAGRAPH
