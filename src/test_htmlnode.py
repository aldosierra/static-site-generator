import unittest
from htmlnode import HTMLNode


class TestHTMLNode(unittest.TestCase):
    def test_p_node(self):
        node = f"{HTMLNode('p', 'This is a p tag')}"
        node2 = 'HTMLNode(p, "This is a p tag", None)'
        self.assertEqual(node, node2)

    def test_a_node(self):
        node = HTMLNode('a', 'Click here', None,
                        {'href': 'https://boot.dev', 'target': '_blank'})
        text_node = f"{node}"
        node2 = 'HTMLNode(a, "Click here", None, href="https://boot.dev"'
        node2 += ' target="_blank")'
        self.assertEqual(text_node, node2)

    def test_h1_node(self):
        node = f"{HTMLNode('h1', 'This is a h1 tag')}"
        node2 = 'HTMLNode(h1, "This is a h1 tag", None)'
        self.assertEqual(node, node2)

    def test_empty_node(self):
        node = f"{HTMLNode()}"
        node2 = "HTMLNode(None, None, None)"
        self.assertEqual(node, node2)


if __name__ == "__main__":
    unittest.main()
