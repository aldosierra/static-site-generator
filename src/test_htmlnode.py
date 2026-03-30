import unittest
from htmlnode import HTMLNode

class TestHTMLNode(unittest.TestCase):
    def test_p_node(self):
        node  = f"{HTMLNode('p', 'This is a p tag')}"
        node2 = "HTMLNode(p, This is a p tag, None, )"
        self.assertEqual(node, node2)

    def test_a_node(self):
        node  = f"{HTMLNode('a', None, None, {'href': 'https://boot.dev', 'target':'_blank'})}"
        node2 = 'HTMLNode(a, None, None, href="https://boot.dev" target="_blank")'
        self.assertEqual(node, node2)

    def test_h1_node(self):
        node  = f"{HTMLNode('h1', 'This is a h1 tag')}"
        node2 = "HTMLNode(h1, This is a h1 tag, None, )"
        self.assertEqual(node, node2)

    def test_empty_node(self):
        node  = f"{HTMLNode()}"
        node2 = "HTMLNode(None, None, None, )"
        self.assertEqual(node, node2)

if __name__ == "__main__":
    unittest.main()
