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

    def test_invalid_list_block_with_inline_text_nodes(self):
        md = """
-This is _the_ **First** `const = "item"` on the list
- This is _the_ **Second** `const = "test"` on the list
- This is _the_ **Third** `const = "and last item";` on the list
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        expected = "<div><p>-This is <i>the</i> <b>First</b> "
        expected += '<code>const = "item"</code> on the list '
        expected += "- This is <i>the</i> <b>Second</b> "
        expected += '<code>const = "test"</code> on the list '
        expected += "- This is <i>the</i> <b>Third</b> "
        expected += '<code>const = "and last item";</code> on the list'
        expected += "</p></div>"
        self.assertEqual(html, expected)

    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        expected = "<div><p>This is <b>bolded</b> paragraph text in "
        expected += "a p tag here</p><p>This is another paragraph with "
        expected += "<i>italic</i> text and <code>code</code> here</p></div>"
        self.assertEqual(html, expected)

    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        expected = "<div><pre><code>This is text that _should_ remain\n"
        expected += "the **same** even with inline stuff\n</code></pre></div>"
        self.assertEqual(html, expected)

    def test_headers_block(self):
        md = """
# Header 1

## Header 2

### Header 3

#### Header 4

##### Header 5

###### Header 6
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        expected = "<div><h1>Header 1</h1><h2>Header 2</h2><h3>Header 3</h3>"
        expected += "<h4>Header 4</h4><h5>Header 5</h5><h6>Header 6</h6></div>"
        self.assertEqual(html, expected)

    def test_headers_block_with_inline_tags(self):
        md = """
# _Header_ 1

## **Header** 2

### `Header` 3

#### _Hea_**der** 4

##### _Header_ **5**

###### Header 6
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        expected = "<div><h1><i>Header</i> 1</h1><h2><b>Header</b> 2</h2>"
        expected += "<h3><code>Header</code> 3</h3><h4><i>Hea</i><b>der</b> 4"
        expected += "</h4><h5><i>Header</i> <b>5</b></h5><h6>Header 6</h6>"
        expected += "</div>"
        self.assertEqual(html, expected)

    def test_quote_block(self):
        md = """
> First line
> Second line
> Third line
> Fourth line
> Fifth line
> Sixth line
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        expected = "<div><blockquote>First line\nSecond line\nThird line\n"
        expected += "Fourth line\nFifth line\nSixth line</blockquote></div>"
        self.assertEqual(html, expected)

    def test_quote_block_without_space(self):
        md = """
>First line
>Second line
>Third line
>Fourth line
>Fifth line
>Sixth line
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        expected = "<div><blockquote>First line\nSecond line\nThird line\n"
        expected += "Fourth line\nFifth line\nSixth line</blockquote></div>"
        self.assertEqual(html, expected)

    def test_quote_block_mix_spacing(self):
        md = """
> First line
> Second line
>Third line
>Fourth line
> Fifth line
>Sixth line
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        expected = "<div><blockquote>First line\nSecond line\nThird line\n"
        expected += "Fourth line\nFifth line\nSixth line</blockquote></div>"
        self.assertEqual(html, expected)

    def test_quote_block_invalid_quote(self):
        md = """
> First line
> Second line
Third line
>Fourth line
> Fifth line
>Sixth line
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        expected = "<div><p>> First line > Second line Third line "
        expected += ">Fourth line > Fifth line >Sixth line</p></div>"
        self.assertEqual(html, expected)

    def test_multiple_quote_blocks(self):
        md = """
> First line
> Second line
>Third line
>Fourth line
> Fifth line
>Sixth line

> First line
> Second line
>Third line
>Fourth line
> Fifth line
>Sixth line

> First line
> Second line
>Third line
>Fourth line
> Fifth line
>Sixth line
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        expected = "<div><blockquote>First line\nSecond line\nThird line\n"
        expected += "Fourth line\nFifth line\nSixth line</blockquote>"
        expected += "<blockquote>First line\nSecond line\nThird line\n"
        expected += "Fourth line\nFifth line\nSixth line</blockquote>"
        expected += "<blockquote>First line\nSecond line\nThird line\n"
        expected += "Fourth line\nFifth line\nSixth line</blockquote></div>"
        self.assertEqual(html, expected)

    def test_all_block_types(self):
        md = """
# This `is` a _header_ block **with** inline tags

## Blocks to test

1. Ordered list
2. Unordered list
3. Code block
4. Header block
5. Quote block
6. Paragraph

```js
async function(data) {
    const testKey = `${data.obj1}-${data.obj2}-${data.obj3}`
    if (testKey?.length < 1) {
        throw "Error"
    }
    const {data: testData} = await GetTestData(testKey);
    if (testData?.data?.length < 1) {
        throw "Error"
    }
    return testData.data;
}
```

## Second header

The same blocks to test but in unordered list

- Ordered list
- Unordered list
- Code block
- Header block
- Quote block
- Paragraph

### Third header

The same blocks to test but in quotes

> Ordered list
> Unordered list
> Code block
> Header block
> Quote block
> Paragraph
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        expected = "<div><h1>This <code>is</code> a <i>header</i> block "
        expected += "<b>with</b> inline tags</h1><h2>Blocks to test</h2>"
        expected += "<ol><li>Ordered list</li><li>Unordered list</li>"
        expected += "<li>Code block</li><li>Header block</li><li>Quote block"
        expected += '</li><li>Paragraph</li></ol><pre><code>async function'
        expected += '(data) {\n    const testKey = `${data.obj1}-${data.obj2}-'
        expected += '${data.obj3}`\n    if (testKey?.length < 1) {\n        '
        expected += 'throw "Error"\n    }\n    const {data: testData} = await '
        expected += 'GetTestData(testKey);\n    if (testData?.data?.length < 1'
        expected += ') {\n        throw "Error"\n    }\n    return testData.'
        expected += 'data;\n}\n</code></pre><h2>Second header</h2><p>The same '
        expected += 'blocks to test but in unordered list</p><ul><li>Ordered '
        expected += 'list</li><li>Unordered list</li><li>Code block</li><li>'
        expected += 'Header block</li><li>Quote block</li><li>Paragraph</li>'
        expected += '</ul><h3>Third header</h3><p>The same blocks to test but '
        expected += 'in quotes</p><blockquote>Ordered list\nUnordered list\n'
        expected += 'Code block\nHeader block\nQuote block\nParagraph'
        expected += '</blockquote></div>'
        self.assertEqual(html, expected)

    def test_quote_block_empty_space(self):
        md = """
> "I am in fact a Hobbit in all but size."
>
> -- J.R.R. Tolkien
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        expected = '<div><blockquote>"I am in fact a Hobbit in all but size."'
        expected += '\n\n-- J.R.R. Tolkien</blockquote></div>'
        self.assertEqual(html, expected)


if __name__ == "__main__":
    unittest.main()
