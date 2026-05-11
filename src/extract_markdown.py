import re

MARKDOWN_IMAGE_PATTERN = re.compile(r"!\[([^\]]*)\]\(([^)]*)\)")
MARKDOWN_LINK_PATTERN = re.compile(r"(?<!\!)\[([^\]]*)\]\(([^)]*)\)")

# Aliases for backwards compatibility with earlier imports in this package.
_MARKDOWN_IMAGE = MARKDOWN_IMAGE_PATTERN
_MARKDOWN_LINK = MARKDOWN_LINK_PATTERN


def extract_markdown_images(text):
    return MARKDOWN_IMAGE_PATTERN.findall(text)


def extract_markdown_links(text):
    return MARKDOWN_LINK_PATTERN.findall(text)
