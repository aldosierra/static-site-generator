from textnode import TextNode, TextType
from copyfiles import copy_content
from generate import generate_content


def main():
    link_node = TextNode(
        "This is some anchore text",
        TextType.LINK,
        "https://www.boot.dev"
    )

    print(link_node)
    copy_content('static', 'public')
    generate_content('content', 'template.html', 'public')
    return


if __name__ == "__main__":
    main()
