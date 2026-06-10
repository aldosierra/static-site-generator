from leafnode import LeafNode
from textnode import TextType, TextNode
from parentnode import ParentNode
from blocks import BlockType, markdown_to_blocks, block_to_block_type
from split import split_nodes_delimiter, split_nodes_image, split_nodes_link


def text_node_to_html(text_node):
    if text_node.text_type not in TextType:
        raise ValueError("All text nodes types need to be part of TextType.")

    match text_node.text_type:
        case TextType.PLAIN:
            return LeafNode(None, text_node.text)
        case TextType.BOLD:
            return LeafNode('b', text_node.text)
        case TextType.ITALIC:
            return LeafNode('i', text_node.text)
        case TextType.CODE:
            return LeafNode('code', text_node.text)
        case TextType.LINK:
            return LeafNode('a', text_node.text, {'href': text_node.url})
        case TextType.IMAGE:
            return LeafNode('img', '',
                            {'src': text_node.url, 'alt': text_node.text})


def text_to_textnodes(text):
    nodes = [TextNode(text, TextType.PLAIN)]
    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    return nodes


def text_to_html(text):
    text_nodes = text_to_textnodes(text)
    return [text_node_to_html(node) for node in text_nodes]


def block_to_list(block):
    splited_block = block.split("\n")
    list_nodes = []
    for line in splited_block:
        splited_line = line.split(' ')
        if len(splited_line) < 2:
            raise ValueError("All list values must have a value")
        new_line = " ".join(splited_line[1:])
        nodes = text_to_html(new_line)
        list_nodes.append(ParentNode('li', nodes))
    return list_nodes


def block_to_html_node(block_type, block):
    if block_type not in BlockType:
        raise ValueError("All block types need to be part of BlockType.")

    match block_type:
        case BlockType.PARAGRAPH:
            return ParentNode('p', text_to_html(block))
        case BlockType.ORDERED_LIST:
            return ParentNode('ol', block_to_list(block))
        case BlockType.UNORDERED_LIST:
            return ParentNode('ul', block_to_list(block))


def markdown_to_html_node(md):
    blocks = markdown_to_blocks(md)
    childs = []
    for block in blocks:
        block_type = block_to_block_type(block)
        if block_type == BlockType.CODE:
            childs.append(LeafNode('code', block))
            continue
        childs.append(block_to_html_node(block_type, block))

    return ParentNode('div', childs)
