from htmlnode import HTMLNode


class ParentNode(HTMLNode):
    def __init__(self, tag, children, props=None):
        super().__init__(tag, None, children, props)

    def to_html(self):
        if self.tag is None:
            raise ValueError("All parent nodes must have a tag.")
        if self.children is None or len(self.children) == 0:
            raise ValueError("All parent nodes must have a child.")
        html = f'<{self.tag}'
        if self.props is not None:
            html += f' {self.props_to_html()}'
        html += '>'
        html += ''.join([child.to_html() for child in self.children])
        html += f'</{self.tag}>'
        return html

    def __repr__(self):
        string = f'ParentNode({self.tag}, ['
        string += ','.join([f'{child}' for child in self.children])
        string += ']'
        if self.props is not None:
            string += f', {self.props_to_html()}'
        string += ')'
        return string
