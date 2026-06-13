import re


def extract_markdown_images(text):
    return re.findall(r"!\[(.*?)\]\((.*?)\)", text)


def extract_markdown_links(text):
    return re.findall(r"(?<!!)\[(.*?)\]\((.*?)\)", text)


def extract_markdown_title(text):
    m = re.search(r"^#\s(.*?)\n?$", text, flags=re.M)
    return m.group(1).strip() if m is not None else None
