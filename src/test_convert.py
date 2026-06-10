from convert import text_node_to_html, text_to_textnodes, markdown_to_html_node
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


class TestConverTextToTextNode(unittest.TestCase):
    def test_all_types(self):
        text = "This is **text** with an _italic_ word and a `code block`"
        text += " and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg)"
        text += " and a [link](https://boot.dev)"
        nodes = text_to_textnodes(text)
        results = [
            TextNode("This is ", TextType.PLAIN),
            TextNode("text", TextType.BOLD),
            TextNode(" with an ", TextType.PLAIN),
            TextNode("italic", TextType.ITALIC),
            TextNode(" word and a ", TextType.PLAIN),
            TextNode("code block", TextType.CODE),
            TextNode(" and an ", TextType.PLAIN),
            TextNode("obi wan image", TextType.IMAGE,
                     "https://i.imgur.com/fJRm4Vk.jpeg"),
            TextNode(" and a ", TextType.PLAIN),
            TextNode("link", TextType.LINK, "https://boot.dev"),
        ]
        self.assertEqual(len(nodes), len(results))
        self.assertListEqual(nodes, results)

    def test_only_plain_type(self):
        text = "This is text with an italic word and a code block"
        text += " and an obi wan image and a link"
        nodes = text_to_textnodes(text)
        results = [
            TextNode(text, TextType.PLAIN),
        ]
        self.assertEqual(len(nodes), len(results))
        self.assertListEqual(nodes, results)

    def test_tag_next_to_each_other(self):
        text = '- This is _the_ **First** `const = "item"` on the list'
        nodes = text_to_textnodes(text)
        expected = [
            TextNode("- This is ", TextType.PLAIN),
            TextNode("the", TextType.ITALIC),
            TextNode(" ", TextType.PLAIN),
            TextNode("First", TextType.BOLD),
            TextNode(" ", TextType.PLAIN),
            TextNode('const = "item"', TextType.CODE),
            TextNode(" on the list", TextType.PLAIN),
        ]
        self.assertListEqual(nodes, expected)



class TestConverMarkdownToHTMLNodes(unittest.TestCase):
    def __init__(self, methodName):
        super().__init__(methodName)
        self.maxDiff = None

    def test_unordered_list_block(self):
        md = """
- First
- Second
- Third
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ul><li>First</li><li>Second</li><li>Third</li></ul></div>"
        )

    def test_unordered_list_block_with_bold_text(self):
        md = """
- **First**
- Second
- Third
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        expected = "<div><ul><li><b>First</b></li><li>Second</li>"
        expected += "<li>Third</li></ul></div>"
        self.assertEqual(html, expected)

    def test_unordered_list_block_with_inline_text_nodes(self):
        md = """
- This is _the_ **First** `const = "item"` on the list
- This is _the_ **Second** `const = "test"` on the list
- This is _the_ **Third** `const = "and last item";` on the list
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        expected = "<div><ul><li>This is <i>the</i> <b>First</b> "
        expected += '<code>const = "item"</code> on the list</li>'
        expected += "<li>This is <i>the</i> <b>Second</b> "
        expected += '<code>const = "test"</code> on the list</li>'
        expected += "<li>This is <i>the</i> <b>Third</b> "
        expected += '<code>const = "and last item";</code> on the list</li>'
        expected += "</ul></div>"
        self.assertEqual(html, expected)

    def test_two_unordered_list_block_with_inline_text_nodes(self):
        md = """
- This is _the_ **First** `const = "item"` on the list
- This is _the_ **Second** `const = "test"` on the list
- This is _the_ **Third** `const = "and last item";` on the list

- This is _the_ **First** `const = "item"` on the list
- This is _the_ **Second** `const = "test"` on the list
- This is _the_ **Third** `const = "and last item";` on the list
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        expected = "<div><ul><li>This is <i>the</i> <b>First</b> "
        expected += '<code>const = "item"</code> on the list</li>'
        expected += "<li>This is <i>the</i> <b>Second</b> "
        expected += '<code>const = "test"</code> on the list</li>'
        expected += "<li>This is <i>the</i> <b>Third</b> "
        expected += '<code>const = "and last item";</code> on the list</li>'
        expected += "</ul>"
        expected += "<ul><li>This is <i>the</i> <b>First</b> "
        expected += '<code>const = "item"</code> on the list</li>'
        expected += "<li>This is <i>the</i> <b>Second</b> "
        expected += '<code>const = "test"</code> on the list</li>'
        expected += "<li>This is <i>the</i> <b>Third</b> "
        expected += '<code>const = "and last item";</code> on the list</li>'
        expected += "</ul></div>"
        self.assertEqual(html, expected)

    def test_ordered_list_block(self):
        md = """
1. First
2. Second
3. Third
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ol><li>First</li><li>Second</li><li>Third</li></ol></div>"
        )

    def test_ordered_list_block_with_bold_text(self):
        md = """
1. **First**
2. Second
3. Third
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        expected = "<div><ol><li><b>First</b></li><li>Second</li>"
        expected += "<li>Third</li></ol></div>"
        self.assertEqual(html, expected)

    def test_ordered_list_block_with_inline_text_nodes(self):
        md = """
1. This is _the_ **First** `const = "item"` on the list
2. This is _the_ **Second** `const = "test"` on the list
3. This is _the_ **Third** `const = "and last item";` on the list
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        expected = "<div><ol><li>This is <i>the</i> <b>First</b> "
        expected += '<code>const = "item"</code> on the list</li>'
        expected += "<li>This is <i>the</i> <b>Second</b> "
        expected += '<code>const = "test"</code> on the list</li>'
        expected += "<li>This is <i>the</i> <b>Third</b> "
        expected += '<code>const = "and last item";</code> on the list</li>'
        expected += "</ol></div>"
        self.assertEqual(html, expected)

    def test_two_ordered_list_block_with_inline_text_nodes(self):
        md = """
1. This is _the_ **First** `const = "item"` on the list
2. This is _the_ **Second** `const = "test"` on the list
3. This is _the_ **Third** `const = "and last item";` on the list

1. This is _the_ **First** `const = "item"` on the list
2. This is _the_ **Second** `const = "test"` on the list
3. This is _the_ **Third** `const = "and last item";` on the list
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        expected = "<div><ol><li>This is <i>the</i> <b>First</b> "
        expected += '<code>const = "item"</code> on the list</li>'
        expected += "<li>This is <i>the</i> <b>Second</b> "
        expected += '<code>const = "test"</code> on the list</li>'
        expected += "<li>This is <i>the</i> <b>Third</b> "
        expected += '<code>const = "and last item";</code> on the list</li>'
        expected += "</ol>"
        expected += "<ol><li>This is <i>the</i> <b>First</b> "
        expected += '<code>const = "item"</code> on the list</li>'
        expected += "<li>This is <i>the</i> <b>Second</b> "
        expected += '<code>const = "test"</code> on the list</li>'
        expected += "<li>This is <i>the</i> <b>Third</b> "
        expected += '<code>const = "and last item";</code> on the list</li>'
        expected += "</ol></div>"
        self.assertEqual(html, expected)

    def test_both_list_types_block_with_inline_text_nodes(self):
        md = """
- This is _the_ **First** `const = "item"` on the list
- This is _the_ **Second** `const = "test"` on the list
- This is _the_ **Third** `const = "and last item";` on the list

1. This is _the_ **First** `const = "item"` on the list
2. This is _the_ **Second** `const = "test"` on the list
3. This is _the_ **Third** `const = "and last item";` on the list
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        expected = "<div><ul><li>This is <i>the</i> <b>First</b> "
        expected += '<code>const = "item"</code> on the list</li>'
        expected += "<li>This is <i>the</i> <b>Second</b> "
        expected += '<code>const = "test"</code> on the list</li>'
        expected += "<li>This is <i>the</i> <b>Third</b> "
        expected += '<code>const = "and last item";</code> on the list</li>'
        expected += "</ul>"
        expected += "<ol><li>This is <i>the</i> <b>First</b> "
        expected += '<code>const = "item"</code> on the list</li>'
        expected += "<li>This is <i>the</i> <b>Second</b> "
        expected += '<code>const = "test"</code> on the list</li>'
        expected += "<li>This is <i>the</i> <b>Third</b> "
        expected += '<code>const = "and last item";</code> on the list</li>'
        expected += "</ol></div>"
        self.assertEqual(html, expected)

    # Este esta fallando, revisalo antes de hacer un nuevo test
    def test_invalid_list_block_with_inline_text_nodes(self):
        md = """
-This is _the_ **First** `const = "item"` on the list
- This is _the_ **Second** `const = "test"` on the list
- This is _the_ **Third** `const = "and last item";` on the list
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        expected = "<div><p>-This is <i>the</i> <b>First</b> "
        expected += '<code>const = "item"</code> on the list'
        expected += "- This is <i>the</i> <b>Second</b> "
        expected += '<code>const = "test"</code> on the list'
        expected += "- This is <i>the</i> <b>Third</b> "
        expected += '<code>const = "and last item";</code> on the list'
        expected += "</p></div>"
        self.assertEqual(html, expected)


if __name__ == "__main__":
    unittest.main()
