from convert import text_node_to_html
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


if __name__ == "__main__":
    unittest.main()
