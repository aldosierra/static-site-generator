class HTMLNode:
    def __init__(self, tag=None, value=None, children=None, props=None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError("Not implemented")

    def props_to_html(self):
        if self.props is None:
            return ""
        props = [f'{key}="{value}"' for key, value in self.props.items()]
        return " ".join(props)

    def __repr__(self):
        string = f'HTMLNode({self.tag}, '
        string += 'None, ' if self.value is None else f'"{self.value}", '
        string += f'{self.children}'
        if self.props is not None:
            string += f", {self.props_to_html()}"
        string += ")"
        return string
