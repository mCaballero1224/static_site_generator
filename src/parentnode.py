from htmlnode import HTMLNode

class ParentNode(HTMLNode):
    def __init__(self, tag: str | None, children: list[HTMLNode] | None,
                 props: dict[str, str] | None = None):
        super().__init__(tag, None, children, props)

    def to_html(self) -> str:
        if self.tag is None:
            raise ValueError("to_html: Parent nodes must have a value")
        if self.children is None:
            raise ValueError("to_html: Parent nodes must have children")
        html = f"<{self.tag}>"
        for child in self.children:
            html += child.to_html()
        html += f"</{self.tag}>"
        return html
