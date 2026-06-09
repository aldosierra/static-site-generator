from enum import Enum
import re


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"


def markdown_to_blocks(markdown):
    blocks = markdown.split("\n\n")
    blocks = [block.strip() for block in blocks if len(block.strip()) > 0]
    return blocks


def block_to_block_type(block):
    if re.search(r'^#{1,6}\s(?<!\n).+\n?$', block):
        return BlockType.HEADING
    elif (re.search(r'^```.*\n', block) and
          re.search(r'\n?```$', block, re.MULTILINE)):
        return BlockType.CODE

    nonFalseValues = [None, True]

    lines = block.split("\n")

    quote = None
    ul = None
    ol = None

    for line in lines:
        if line.startswith("> ") and quote in nonFalseValues:
            if ul or ol:
                return BlockType.PARAGRAPH
            quote = True
            continue
        if line.startswith("- ") and ul in nonFalseValues:
            if quote or ol:
                return BlockType.PARAGRAPH
            ul = True
            continue
        if re.match(r'^\d+\.\s', line) and ol in nonFalseValues:
            if ul or quote:
                return BlockType.PARAGRAPH
            ol = True
            continue

    if quote:
        return BlockType.QUOTE
    elif ul:
        return BlockType.UNORDERED_LIST
    elif ol:
        return BlockType.ORDERED_LIST
    else:
        return BlockType.PARAGRAPH
    # elif all([line.startswith("> ") for line in lines]):
    #     return BlockType.QUOTE
    # elif all([line.startswith("- ") for line in lines]):
    #     return BlockType.UNORDERED_LIST
    # elif all([re.match(r'^\d+\.\s', line) for line in lines]):
    #     return BlockType.ORDERED_LIST
    # return BlockType.PARAGRAPH
