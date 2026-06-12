from textnode import TextNode, TextType
from copyfiles import copy_content


def main():
    link_node = TextNode(
        "This is some anchore text",
        TextType.LINK,
        "https://www.boot.dev"
    )

    print(link_node)
    copy_content('static', 'public')
    return


if __name__ == "__main__":
    main()
