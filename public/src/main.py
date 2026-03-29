from textnode import TextNode, TextType

def main():
    link_node = TextNode(
        "This is some anchore text",
        TextType.LINK,
        "https://www.boot.dev"
    )

    print(link_node)
    return

if __name__ == "__main__":
    main()
