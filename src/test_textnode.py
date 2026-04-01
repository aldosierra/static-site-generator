import unittest
from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    def test_eq_bold(self):
        bold = TextNode("This is a text node", TextType.BOLD)
        bold2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(bold, bold2)

    def test_eq_italic(self):
        italic = TextNode("This is a text node", TextType.ITALIC, None)
        italic2 = TextNode("This is a text node", TextType.ITALIC)
        self.assertEqual(italic, italic2)

    def test_eq_link(self):
        link = TextNode("This is a text node", TextType.LINK,
                        "https://boot.dev")
        link2 = TextNode("This is a text node", TextType.LINK,
                         "https://boot.dev")
        self.assertEqual(link, link2)

    def test_eq_image(self):
        image = TextNode("This is a text node", TextType.IMAGE, "random.jpg")
        image2 = TextNode("This is a text node", TextType.IMAGE, "random.jpg")
        self.assertEqual(image, image2)

    def test_eq_code(self):
        code = TextNode("This is a text node", TextType.CODE)
        code2 = TextNode("This is a text node", TextType.CODE, None)
        self.assertEqual(code, code2)

    def test_eq_plain(self):
        plain = TextNode("This is a text node", TextType.PLAIN)
        plain2 = TextNode("This is a text node", TextType.PLAIN, None)
        self.assertEqual(plain, plain2)

    def test_not_eq_type(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.PLAIN)
        self.assertNotEqual(node, node2)

    def test_not_eq_text(self):
        node = TextNode("This is a text node", TextType.PLAIN)
        node2 = TextNode("This is a text nodo", TextType.PLAIN)
        self.assertNotEqual(node, node2)

    def test_not_eq_url(self):
        node = TextNode("This is a text node", TextType.LINK,
                        "https://boot.dev")
        node2 = TextNode("This is a text node", TextType.LINK,
                         "https://boot.dov")
        self.assertNotEqual(node, node2)

    def test_not_eq_type_url(self):
        node = TextNode("This is a text node", TextType.IMAGE,
                        "https://boot.dev")
        node2 = TextNode("This is a text node", TextType.LINK,
                         "https://boot.dev")
        self.assertNotEqual(node, node2)


if __name__ == "__main__":
    unittest.main()
