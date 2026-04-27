from textnode import TextType, TextNode
from extract import extract_markdown_images, extract_markdown_links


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


def split_nodes_image(nodes):
    new_nodes = []
    for node in nodes:
        images = extract_markdown_images(node.text)
        if len(images) == 0:
            new_nodes.append(node)
            continue
        idx = 0
        key = 0
        img = images.pop(0)
        img_str = f"![{img[0]}]({img[1]})"
        img_len = len(img_str)
        while key + img_len <= len(node.text):
            chars = node.text[key:key+2]
            if (
                chars != "![" or
                node.text[key:key+img_len] != img_str
            ):
                key += 1
                continue
            if key > idx:
                new_nodes.append(
                    TextNode(node.text[idx:key], TextType.PLAIN)
                )
            new_nodes.append(TextNode(img[0], TextType.IMAGE, img[1]))
            idx = key + img_len
            key = idx
            if len(images) == 0:
                break
            img = images.pop(0)
            img_str = f"![{img[0]}]({img[1]})"
            img_len = len(img_str)
        if idx < (len(node.text) - 1):
            new_nodes.append(TextNode(node.text[idx:], TextType.PLAIN))
    return new_nodes


def split_nodes_link(nodes):
    new_nodes = []
    for node in nodes:
        links = extract_markdown_links(node.text)
        if len(links) == 0:
            new_nodes.append(node)
            continue
        idx = 0
        key = 0
        link = links.pop(0)
        link_str = f"[{link[0]}]({link[1]})"
        link_len = len(link_str)
        while key + link_len <= len(node.text):
            char = node.text[key]
            if (
                char != "[" or
                node.text[key:key+link_len] != link_str
            ):
                key += 1
                continue
            if key > idx:
                new_nodes.append(
                    TextNode(node.text[idx:key], TextType.PLAIN)
                )
            new_nodes.append(TextNode(link[0], TextType.LINK, link[1]))
            idx = key + link_len
            key = idx
            if len(links) == 0:
                break
            link = links.pop(0)
            link_str = f"[{link[0]}]({link[1]})"
            link_len = len(link_str)
        if idx < (len(node.text) - 1):
            new_nodes.append(TextNode(node.text[idx:], TextType.PLAIN))
    return new_nodes
