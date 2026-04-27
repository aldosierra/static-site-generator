import unittest
from textnode import TextNode, TextType
from split import split_nodes_delimiter, split_nodes_link, split_nodes_image


class TestSplitTextNode(unittest.TestCase):
    def test_one_split(self):
        old_node = TextNode("This is a **test**", TextType.PLAIN)
        split_nodes = split_nodes_delimiter([old_node], "**", TextType.BOLD)
        results = [
            ("This is a ", TextType.PLAIN),
            ("test", TextType.BOLD)
        ]

        self.assertEqual(len(split_nodes), 2)
        for key in range(len(split_nodes)):
            node = split_nodes[key]
            self.assertEqual(node.text, results[key][0])
            self.assertEqual(node.text_type, results[key][1])

    def test_start_one_split(self):
        old_node = TextNode("**This** is a test", TextType.PLAIN)
        split_nodes = split_nodes_delimiter([old_node], "**", TextType.BOLD)
        results = [
            ("This", TextType.BOLD),
            (" is a test", TextType.PLAIN)
        ]

        self.assertEqual(len(split_nodes), 2)
        for key in range(len(split_nodes)):
            node = split_nodes[key]
            self.assertEqual(node.text, results[key][0])
            self.assertEqual(node.text_type, results[key][1])

    def test_two_splits(self):
        old_node = TextNode("**This** is a **test**", TextType.PLAIN)
        split_nodes = split_nodes_delimiter([old_node], "**", TextType.BOLD)
        results = [
            ("This", TextType.BOLD),
            (" is a ", TextType.PLAIN),
            ("test", TextType.BOLD),
        ]

        self.assertEqual(len(split_nodes), 3)
        for key in range(len(split_nodes)):
            node = split_nodes[key]
            self.assertEqual(node.text, results[key][0])
            self.assertEqual(node.text_type, results[key][1])

    def test_two_nodes(self):
        nodes = [
            TextNode("This is the **first** test", TextType.PLAIN),
            TextNode("This is the **second** test", TextType.PLAIN),
        ]
        split_nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
        results = [
            ("This is the ", TextType.PLAIN),
            ("first", TextType.BOLD),
            (" test", TextType.PLAIN),
            ("This is the ", TextType.PLAIN),
            ("second", TextType.BOLD),
            (" test", TextType.PLAIN)
        ]

        self.assertEqual(len(split_nodes), 6)
        for key in range(len(split_nodes)):
            node = split_nodes[key]
            self.assertEqual(node.text, results[key][0])
            self.assertEqual(node.text_type, results[key][1])

    def test_one_char_delimiter(self):
        nodes = [
            TextNode("This is the `first` test", TextType.PLAIN),
            TextNode("This is the `second` test", TextType.PLAIN),
        ]
        split_nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
        results = [
            ("This is the ", TextType.PLAIN),
            ("first", TextType.CODE),
            (" test", TextType.PLAIN),
            ("This is the ", TextType.PLAIN),
            ("second", TextType.CODE),
            (" test", TextType.PLAIN)
        ]

        self.assertEqual(len(split_nodes), 6)
        for key in range(len(split_nodes)):
            node = split_nodes[key]
            self.assertEqual(node.text, results[key][0])
            self.assertEqual(node.text_type, results[key][1])

    def test_ignore_other_delimiter(self):
        nodes = [
            TextNode("This _is the_ `first` test", TextType.PLAIN),
            TextNode("This **is the** `second` test", TextType.PLAIN),
        ]
        split_nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
        results = [
            ("This _is the_ ", TextType.PLAIN),
            ("first", TextType.CODE),
            (" test", TextType.PLAIN),
            ("This **is the** ", TextType.PLAIN),
            ("second", TextType.CODE),
            (" test", TextType.PLAIN)
        ]

        self.assertEqual(len(split_nodes), 6)
        for key in range(len(split_nodes)):
            node = split_nodes[key]
            self.assertEqual(node.text, results[key][0])
            self.assertEqual(node.text_type, results[key][1])

    def test_first_middle_end(self):
        nodes = [
            TextNode("_This_ is _the_ first _test_", TextType.PLAIN),
            TextNode("_This_ is _the_ second _test_", TextType.PLAIN),
        ]
        split_nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
        results = [
            ("This", TextType.ITALIC),
            (" is ", TextType.PLAIN),
            ("the", TextType.ITALIC),
            (" first ", TextType.PLAIN),
            ("test", TextType.ITALIC),
            ("This", TextType.ITALIC),
            (" is ", TextType.PLAIN),
            ("the", TextType.ITALIC),
            (" second ", TextType.PLAIN),
            ("test", TextType.ITALIC)
        ]

        self.assertEqual(len(split_nodes), 10)
        for key in range(len(split_nodes)):
            node = split_nodes[key]
            self.assertEqual(node.text, results[key][0])
            self.assertEqual(node.text_type, results[key][1])

    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)" +
            " and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.PLAIN
        )
        split_nodes = split_nodes_image([node])
        results = [
            TextNode("This is text with an ", TextType.PLAIN),
            TextNode("image", TextType.IMAGE,
                     "https://i.imgur.com/zjjcJKZ.png"),
            TextNode(" and another ", TextType.PLAIN),
            TextNode("second image", TextType.IMAGE,
                     "https://i.imgur.com/3elNhQu.png"),
        ]

        self.assertEqual(len(split_nodes), 4)
        self.assertListEqual(split_nodes, results)

    def test_split_start_image(self):
        node = TextNode(
            "![Starting with image](https://i.imgur.com/zjjcJKZ.png)" +
            " but ending with plain text",
            TextType.PLAIN
        )
        split_nodes = split_nodes_image([node])
        results = [
            TextNode("Starting with image", TextType.IMAGE,
                     "https://i.imgur.com/zjjcJKZ.png"),
            TextNode(" but ending with plain text", TextType.PLAIN)
        ]

        self.assertEqual(len(split_nodes), 2)
        self.assertListEqual(split_nodes, results)

    def test_split_ending_image(self):
        node = TextNode(
            "Starting with text " +
            "![but ending with image](https://i.imgur.com/zjjcJKZ.png)",
            TextType.PLAIN
        )
        split_nodes = split_nodes_image([node])
        results = [
            TextNode("Starting with text ", TextType.PLAIN),
            TextNode("but ending with image", TextType.IMAGE,
                     "https://i.imgur.com/zjjcJKZ.png"),
        ]

        self.assertEqual(len(split_nodes), 2)
        self.assertListEqual(split_nodes, results)

    def test_split_only_one_image(self):
        node = TextNode(
            "![Only one image](https://i.imgur.com/zjjcJKZ.png)",
            TextType.PLAIN
        )
        split_nodes = split_nodes_image([node])
        results = [
            TextNode("Only one image", TextType.IMAGE,
                     "https://i.imgur.com/zjjcJKZ.png"),
        ]

        self.assertEqual(len(split_nodes), 1)
        self.assertListEqual(split_nodes, results)

    def test_split_only_images(self):
        node = TextNode(
            "![Only images](https://i.imgur.com/zjjcJKZ.png)" +
            "![ second image](https://i.imgur.com/adfGER.png)" +
            "![ third image](https://i.imgur.com/jsdkRUW.png)",
            TextType.PLAIN
        )
        split_nodes = split_nodes_image([node])
        results = [
            TextNode("Only images", TextType.IMAGE,
                     "https://i.imgur.com/zjjcJKZ.png"),
            TextNode(" second image", TextType.IMAGE,
                     "https://i.imgur.com/adfGER.png"),
            TextNode(" third image", TextType.IMAGE,
                     "https://i.imgur.com/jsdkRUW.png"),
        ]

        self.assertEqual(len(split_nodes), 3)
        self.assertListEqual(split_nodes, results)

    def test_split_image_with_link(self):
        node = TextNode(
            "This is text and [not an image](https://i.imgur.com/jsdkRUW.png)",
            TextType.PLAIN
        )
        split_nodes = split_nodes_image([node])
        results = [
            TextNode(
                "This is text and [not an image]" +
                "(https://i.imgur.com/jsdkRUW.png)",
                TextType.PLAIN
            )
        ]

        self.assertEqual(len(split_nodes), 1)
        self.assertListEqual(split_nodes, results)

    def test_split_empty_image(self):
        node = TextNode(
            "This an empty image ![]()",
            TextType.PLAIN
        )
        split_nodes = split_nodes_image([node])
        results = [
            TextNode("This an empty image ", TextType.PLAIN),
            TextNode("", TextType.IMAGE, "")
        ]

        self.assertEqual(len(split_nodes), 2)
        self.assertListEqual(split_nodes, results)

    def test_split_start_and_ending_image(self):
        node = TextNode(
            "![Starting](https://i.imgur.com/jsdkRUW.png) with an image" +
            " and ![ending with an image](https://i.imgur.com/afafSGKP.png)",
            TextType.PLAIN
        )
        split_nodes = split_nodes_image([node])
        results = [
            TextNode("Starting", TextType.IMAGE,
                     "https://i.imgur.com/jsdkRUW.png"),
            TextNode(" with an image and ", TextType.PLAIN),
            TextNode("ending with an image", TextType.IMAGE,
                     "https://i.imgur.com/afafSGKP.png")
        ]

        self.assertEqual(len(split_nodes), 3)
        self.assertListEqual(split_nodes, results)

    def test_split_images_multiple_nodes(self):
        nodes = [
            TextNode(
                "Text with an ![image](https://i.imgur.com/zjjcJKZ.png)" +
                " and ![second image](https://i.imgur.com/3elNhQu.png)",
                TextType.PLAIN
            ),
            TextNode(
                "Second node ![image](https://i.imgur.com/zjjcJKZ.png)" +
                " and ![second image](https://i.imgur.com/3elNhQu.png)",
                TextType.PLAIN
            ),
            TextNode(
                "Third node ![image](https://i.imgur.com/zjjcJKZ.png)" +
                " and ![second image](https://i.imgur.com/3elNhQu.png)",
                TextType.PLAIN
            )
        ]
        split_nodes = split_nodes_image(nodes)
        results = [
            TextNode("Text with an ", TextType.PLAIN),
            TextNode("image", TextType.IMAGE,
                     "https://i.imgur.com/zjjcJKZ.png"),
            TextNode(" and ", TextType.PLAIN),
            TextNode("second image", TextType.IMAGE,
                     "https://i.imgur.com/3elNhQu.png"),
            TextNode("Second node ", TextType.PLAIN),
            TextNode("image", TextType.IMAGE,
                     "https://i.imgur.com/zjjcJKZ.png"),
            TextNode(" and ", TextType.PLAIN),
            TextNode("second image", TextType.IMAGE,
                     "https://i.imgur.com/3elNhQu.png"),
            TextNode("Third node ", TextType.PLAIN),
            TextNode("image", TextType.IMAGE,
                     "https://i.imgur.com/zjjcJKZ.png"),
            TextNode(" and ", TextType.PLAIN),
            TextNode("second image", TextType.IMAGE,
                     "https://i.imgur.com/3elNhQu.png")
        ]

        self.assertEqual(len(split_nodes), 12)
        self.assertListEqual(split_nodes, results)

    def test_split_links(self):
        node = TextNode(
            "This is text with a [link](https://boot.dev)" +
            " and another [second link](https://archlinux.org)",
            TextType.PLAIN
        )
        split_nodes = split_nodes_link([node])
        results = [
            TextNode("This is text with a ", TextType.PLAIN),
            TextNode("link", TextType.LINK,
                     "https://boot.dev"),
            TextNode(" and another ", TextType.PLAIN),
            TextNode("second link", TextType.LINK,
                     "https://archlinux.org"),
        ]

        self.assertEqual(len(split_nodes), 4)
        self.assertListEqual(split_nodes, results)

    def test_split_start_link(self):
        node = TextNode(
            "[Starting with link](https://boot.dev)" +
            " but ending with plain text",
            TextType.PLAIN
        )
        split_nodes = split_nodes_link([node])
        results = [
            TextNode("Starting with link", TextType.LINK,
                     "https://boot.dev"),
            TextNode(" but ending with plain text", TextType.PLAIN)
        ]

        self.assertEqual(len(split_nodes), 2)
        self.assertListEqual(split_nodes, results)

    def test_split_ending_link(self):
        node = TextNode(
            "Starting with text " +
            "[but ending with link](https://boot.dev)",
            TextType.PLAIN
        )
        split_nodes = split_nodes_link([node])
        results = [
            TextNode("Starting with text ", TextType.PLAIN),
            TextNode("but ending with link", TextType.LINK,
                     "https://boot.dev"),
        ]

        self.assertEqual(len(split_nodes), 2)
        self.assertListEqual(split_nodes, results)

    def test_split_only_one_link(self):
        node = TextNode(
            "[Only one link](https://boot.dev)",
            TextType.PLAIN
        )
        split_nodes = split_nodes_link([node])
        results = [
            TextNode("Only one link", TextType.LINK,
                     "https://boot.dev"),
        ]

        self.assertEqual(len(split_nodes), 1)
        self.assertListEqual(split_nodes, results)

    def test_split_only_links(self):
        node = TextNode(
            "[Only links](https://boot.dev)" +
            "[ second link](https://archlinux.org)" +
            "[ third link](https://nixos.org)",
            TextType.PLAIN
        )
        split_nodes = split_nodes_link([node])
        results = [
            TextNode("Only links", TextType.LINK,
                     "https://boot.dev"),
            TextNode(" second link", TextType.LINK,
                     "https://archlinux.org"),
            TextNode(" third link", TextType.LINK,
                     "https://nixos.org"),
        ]

        self.assertEqual(len(split_nodes), 3)
        self.assertListEqual(split_nodes, results)

    def test_split_link_with_image(self):
        node = TextNode(
            "This is text and ![not a link](https://i.imgur.com/jsdkRUW.png)",
            TextType.PLAIN
        )
        split_nodes = split_nodes_link([node])
        results = [
            TextNode(
                "This is text and ![not a link]" +
                "(https://i.imgur.com/jsdkRUW.png)",
                TextType.PLAIN
            )
        ]

        self.assertEqual(len(split_nodes), 1)
        self.assertListEqual(split_nodes, results)

    def test_split_empty_link(self):
        node = TextNode(
            "This an empty link []()",
            TextType.PLAIN
        )
        split_nodes = split_nodes_link([node])
        results = [
            TextNode("This an empty link ", TextType.PLAIN),
            TextNode("", TextType.LINK, "")
        ]

        self.assertEqual(len(split_nodes), 2)
        self.assertListEqual(split_nodes, results)

    def test_split_start_and_ending_link(self):
        node = TextNode(
            "[Starting](https://boot.dev) with a link" +
            " and [ending with a link](https://archlinux.org)",
            TextType.PLAIN
        )
        split_nodes = split_nodes_link([node])
        results = [
            TextNode("Starting", TextType.LINK,
                     "https://boot.dev"),
            TextNode(" with a link and ", TextType.PLAIN),
            TextNode("ending with a link", TextType.LINK,
                     "https://archlinux.org")
        ]

        self.assertEqual(len(split_nodes), 3)
        self.assertListEqual(split_nodes, results)

    def test_split_links_multiple_nodes(self):
        nodes = [
            TextNode(
                "This is text with a [link](https://boot.dev)" +
                " and another [second link](https://archlinux.org)",
                TextType.PLAIN
            ),
            TextNode(
                "Second node [link](https://boot.dev)" +
                " and another [second link](https://archlinux.org)",
                TextType.PLAIN
            ),
            TextNode(
                "Third node [link](https://boot.dev)" +
                " and another [second link](https://archlinux.org)",
                TextType.PLAIN
            )
        ]
        split_nodes = split_nodes_link(nodes)
        results = [
            TextNode("This is text with a ", TextType.PLAIN),
            TextNode("link", TextType.LINK,
                     "https://boot.dev"),
            TextNode(" and another ", TextType.PLAIN),
            TextNode("second link", TextType.LINK,
                     "https://archlinux.org"),
            TextNode("Second node ", TextType.PLAIN),
            TextNode("link", TextType.LINK,
                     "https://boot.dev"),
            TextNode(" and another ", TextType.PLAIN),
            TextNode("second link", TextType.LINK,
                     "https://archlinux.org"),
            TextNode("Third node ", TextType.PLAIN),
            TextNode("link", TextType.LINK,
                     "https://boot.dev"),
            TextNode(" and another ", TextType.PLAIN),
            TextNode("second link", TextType.LINK,
                     "https://archlinux.org"),
        ]

        self.assertEqual(len(split_nodes), 12)
        self.assertListEqual(split_nodes, results)


if __name__ == "__main__":
    unittest.main()
