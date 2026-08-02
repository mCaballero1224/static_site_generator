class HTMLNode:
    def __init__(self,
                 tag: str | None = None, 
                 value: str | None = None,
                 children: list[HTMLNode] | None = None,
                 props: dict[str, str] | None = None) -> None:
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props
    def to_html(self) -> str:
        raise NotImplementedError("to_html: Method not implemented")

    def props_to_html(self) -> str:
        if self.props is None:
            return ""
        html = ""
        for prop in self.props:
            html += f' {prop}="{self.props[prop]}"'
        return html

    def __repr__(self):
        return f"HTMLNode({self.tag}, {self.value}, children: {self.children}, {self.props})" 

class LeafNode(HTMLNode):
    def __init__(self, tag: str | None,
                 value: str | None,
                 props: dict[str, str] | None = None) -> None:
        super().__init__(tag, value, None, props)

    def to_html(self) -> str:
        if self.value is None:
            raise ValueError("to_html: Leaf nodes must have a value")
        if self.tag is None:
            return self.value
        return f"<{self.tag}{self.props}>{self.value}</{self.tag}"

    def __repr__(self):
        return f"LeafNode({self.tag}, {self.value}, {self.props})" 
