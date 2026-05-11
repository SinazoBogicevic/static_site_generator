def markdown_to_blocks(markdown):
    blocks = []
    for block in markdown.split("\n\n"):
        stripped = block.strip()
        if stripped:
            blocks.append(stripped)
    return blocks
