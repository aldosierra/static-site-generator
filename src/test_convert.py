from convert import text_node_to_html, split_nodes_delimiter
from textnode import TextNode, TextType
import unittest


class TestConverTextNodeToHTML(unittest.TestCase):
    def test_text(self):
        text = TextNode("This is a text node", TextType.PLAIN)
        html = text_node_to_html(text)
        self.assertEqual(html.tag, None)
        self.assertEqual(html.value, "This is a text node")
        self.assertEqual(html.to_html(), "This is a text node")

    def test_bold(self):
        text = TextNode("This is bold text node", TextType.BOLD)
        html = text_node_to_html(text)
        self.assertEqual(html.tag, 'b')
        self.assertEqual(html.value, "This is bold text node")
        self.assertEqual(html.to_html(), "<b>This is bold text node</b>")

    def test_italic(self):
        text = TextNode("This is italic text node", TextType.ITALIC)
        html = text_node_to_html(text)
        self.assertEqual(html.tag, 'i')
        self.assertEqual(html.value, "This is italic text node")
        self.assertEqual(html.to_html(), "<i>This is italic text node</i>")

    def test_code(self):
        text = TextNode("This is code text node", TextType.CODE)
        html = text_node_to_html(text)
        self.assertEqual(html.tag, 'code')
        self.assertEqual(html.value, "This is code text node")
        self.assertEqual(html.to_html(), "<code>This is code text node</code>")

    def test_link(self):
        text = TextNode("This is a link text node", TextType.LINK,
                        "https://boot.dev")
        html = text_node_to_html(text)
        self.assertEqual(html.tag, 'a')
        self.assertEqual(html.value, "This is a link text node")
        self.assertEqual(html.props_to_html(), 'href="https://boot.dev"')
        self.assertEqual(
            html.to_html(),
            '<a href="https://boot.dev">This is a link text node</a>'
        )

    def test_image(self):
        text = TextNode("This is an image node", TextType.IMAGE, "file.png")
        html = text_node_to_html(text)
        self.assertEqual(html.tag, 'img')
        self.assertEqual(html.value, '')
        self.assertEqual(html.props_to_html(),
                         'src="file.png" alt="This is an image node"')
        self.assertEqual(
            html.to_html(),
            '<img src="file.png" alt="This is an image node"></img>'
        )


class TestSplitTextNodeToHTML(unittest.TestCase):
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


if __name__ == "__main__":
    unittest.main()
