from leafnode import LeafNode
from textnode import TextType, TextNode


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


def split_nodes_delimiter(nodes, delimiter, text_type):
    new_nodes = []
    for node in nodes:
        if node.text_type != TextType.PLAIN:
            new_nodes.append(node)
            continue
        idx = 0
        open_delimiter = False
        for key in range(len(node.text)):
            char = node.text[key]
            if (
                char not in delimiter or
                key + len(delimiter) > len(node.text) or
                node.text[key:key+len(delimiter)] != delimiter
            ):
                continue
            new_type = TextType.PLAIN
            if not open_delimiter:
                open_delimiter = True
            else:
                open_delimiter = False
                new_type = text_type
            if key > idx:
                new_nodes.append(TextNode(node.text[idx:key], new_type))
            idx = key + len(delimiter)
        if open_delimiter:
            raise "Matching closing delimiter is not found."
        if idx < (len(node.text) - 1):
            new_nodes.append(TextNode(node.text[idx:], TextType.PLAIN))
    return new_nodes
