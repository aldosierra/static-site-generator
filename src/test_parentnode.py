from parentnode import ParentNode
from leafnode import LeafNode
import unittest


class TestParentNode(unittest.TestCase):
    def __init__(self, methodName):
        super().__init__(methodName)
        self.maxDiff = None

    def test_to_html_with_children(self):
        child = LeafNode('span', 'child')
        parent = ParentNode('div', [child])
        result = '<div><span>child</span></div>'
        self.assertEqual(parent.to_html(), result)

    def test_to_html_with_children_prop(self):
        child = LeafNode('span', 'child', {'background': 'gray'})
        parent = ParentNode('div', [child])
        result = '<div><span background="gray">child</span></div>'
        self.assertEqual(parent.to_html(), result)

    def test_to_html_with_parent_prop(self):
        child = LeafNode('span', 'child')
        parent = ParentNode('div', [child],
                            {'background': 'gray', 'foreground': 'white'})
        result = '<div background="gray" foreground="white"><span>child'
        result += '</span></div>'
        self.assertEqual(parent.to_html(), result)

    def test_to_html_with_grandchildren(self):
        child = LeafNode('p', 'child')
        parent = ParentNode('div', [child])
        grandparent = ParentNode('body', [parent])
        result = '<body><div><p>child</p></div></body>'
        self.assertEqual(grandparent.to_html(), result)

    def test_to_html_five_children(self):
        children = [
            LeafNode(None, 'My '),
            LeafNode('i', 'parents '),
            LeafNode(None, 'have '),
            LeafNode('b', 'five '),
            LeafNode('a', 'children', {'href': 'https://boot.dev'})
        ]
        parent = ParentNode('div', children)
        result = '<div>My <i>parents </i>have <b>five </b>'
        result += '<a href="https://boot.dev">children</a></div>'
        self.assertEqual(parent.to_html(), result)

    def test_to_html_two_parents_five_children_each(self):
        children = [
            LeafNode(None, 'My '),
            LeafNode('i', 'parents '),
            LeafNode(None, 'have '),
            LeafNode('b', 'five '),
            LeafNode('a', 'children', {'href': 'https://boot.dev'})
        ]
        parents = [
            ParentNode('div', children.copy()),
            ParentNode('div', children.copy())
        ]
        grandparent = ParentNode('body', parents)
        result = '<body>'
        result += '<div>My <i>parents </i>have <b>five </b>'
        result += '<a href="https://boot.dev">children</a></div>'
        result += '<div>My <i>parents </i>have <b>five </b>'
        result += '<a href="https://boot.dev">children</a></div>'
        result += '</body>'
        self.assertEqual(grandparent.to_html(), result)

    def test_to_html_five_gen_two_each(self):
        fifth_gen = [
            LeafNode('p', 'fifth '),
            LeafNode('a', 'gen',
                     {'href': 'https://boot.dev', 'target': '_blank'}),
        ]
        fourth_gen = [
            ParentNode('div', fifth_gen.copy(),
                       {'margin': '5px', 'padding': '10px'}),
            ParentNode('div', fifth_gen.copy(),
                       {'margin': '3px', 'padding': '8px'}),
        ]
        third_gen = [
            ParentNode('div', fourth_gen.copy(),
                       {'margin': '4px, 5px', 'padding': '2px'}),
            ParentNode('div', fourth_gen.copy(),
                       {'margin': '4px, 5px', 'padding': '2px'})
        ]
        second_gen = [
            ParentNode('div', third_gen.copy()),
            ParentNode('div', third_gen.copy())
        ]
        first_gen = ParentNode('body', second_gen,
                               {'background': 'black', 'foreground': 'white'})
        result = '<body background="black" foreground="white">'
        result += '<div>'
        result += '<div margin="4px, 5px" padding="2px">'
        result += '<div margin="5px" padding="10px">'
        result += '<p>fifth </p>'
        result += '<a href="https://boot.dev" target="_blank">gen</a>'
        result += '</div>'
        result += '<div margin="3px" padding="8px">'
        result += '<p>fifth </p>'
        result += '<a href="https://boot.dev" target="_blank">gen</a>'
        result += '</div>'
        result += '</div>'
        result += '<div margin="4px, 5px" padding="2px">'
        result += '<div margin="5px" padding="10px">'
        result += '<p>fifth </p>'
        result += '<a href="https://boot.dev" target="_blank">gen</a>'
        result += '</div>'
        result += '<div margin="3px" padding="8px">'
        result += '<p>fifth </p>'
        result += '<a href="https://boot.dev" target="_blank">gen</a>'
        result += '</div>'
        result += '</div>'
        result += '</div>'
        result += '<div>'
        result += '<div margin="4px, 5px" padding="2px">'
        result += '<div margin="5px" padding="10px">'
        result += '<p>fifth </p>'
        result += '<a href="https://boot.dev" target="_blank">gen</a>'
        result += '</div>'
        result += '<div margin="3px" padding="8px">'
        result += '<p>fifth </p>'
        result += '<a href="https://boot.dev" target="_blank">gen</a>'
        result += '</div>'
        result += '</div>'
        result += '<div margin="4px, 5px" padding="2px">'
        result += '<div margin="5px" padding="10px">'
        result += '<p>fifth </p>'
        result += '<a href="https://boot.dev" target="_blank">gen</a>'
        result += '</div>'
        result += '<div margin="3px" padding="8px">'
        result += '<p>fifth </p>'
        result += '<a href="https://boot.dev" target="_blank">gen</a>'
        result += '</div>'
        result += '</div>'
        result += '</div>'
        result += '</body>'
        self.assertEqual(first_gen.to_html(), result)


if __name__ == "__main__":
    unittest.main()
