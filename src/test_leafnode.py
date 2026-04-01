from leafnode import LeafNode
import unittest


class TestLeafNode(unittest.TestCase):
    def test_leaf_to_html_p(self):
        leaf = LeafNode("p", "This is a pargraph").to_html()
        expected = "<p>This is a pargraph</p>"
        self.assertEqual(leaf, expected)

    def test_leaf_to_html_a(self):
        leaf = LeafNode("a", "This is a link",
                        {"href": "https://boot.dev"}).to_html()
        expected = '<a href="https://boot.dev">This is a link</a>'
        self.assertEqual(leaf, expected)

    def test_leaf_to_html_h1(self):
        leaf = LeafNode("h1", "This is a header 1").to_html()
        expected = '<h1>This is a header 1</h1>'
        self.assertEqual(leaf, expected)

    def test_leaf_to_html_bold(self):
        leaf = LeafNode("b", "This is bold text").to_html()
        expected = '<b>This is bold text</b>'
        self.assertEqual(leaf, expected)

    def test_leaf_to_html_italic(self):
        leaf = LeafNode("i", "This is italic text").to_html()
        expected = '<i>This is italic text</i>'
        self.assertEqual(leaf, expected)

    def test_leaf_to_html_raw(self):
        leaf = LeafNode(None, "This is raw text").to_html()
        expected = 'This is raw text'
        self.assertEqual(leaf, expected)

    def test_leaf_repr_p(self):
        leaf = f'{LeafNode("p", "This is a pargraph")}'
        expected = 'LeafNode(p, "This is a pargraph")'
        self.assertEqual(leaf, expected)

    def test_leaf_repr_a(self):
        node = LeafNode("a", "This is a link",
                        {"href": "https://boot.dev"})
        leaf = f"{node}"
        expected = 'LeafNode(a, "This is a link", href="https://boot.dev")'
        self.assertEqual(leaf, expected)

    def test_leaf_repr_h1(self):
        leaf = f'{LeafNode("h1", "This is a header 1")}'
        expected = 'LeafNode(h1, "This is a header 1")'
        self.assertEqual(leaf, expected)

    def test_leaf_repr_bold(self):
        leaf = f'{LeafNode("b", "This is bold text")}'
        expected = 'LeafNode(b, "This is bold text")'
        self.assertEqual(leaf, expected)

    def test_leaf_repr_italic(self):
        leaf = f'{LeafNode("i", "This is italic text")}'
        expected = 'LeafNode(i, "This is italic text")'
        self.assertEqual(leaf, expected)

    def test_leaf_repr_raw(self):
        leaf = f'{LeafNode(None, "This is raw text")}'
        expected = 'LeafNode(None, "This is raw text")'
        self.assertEqual(leaf, expected)


if __name__ == "__main__":
    unittest.main()
