from enum import Enum

class TextType(Enum):
    TEXT  = "text"
    BOLD = "bold"
    ITALIC = "italic"
    CODE = "code"
    LINK = "link"
    IMAGE = "image"

class TextNode:
    def __init__(self, text: str,
                 type: TextType,
                 url: str | None = None) -> None:
        self.text = text
        self.type = type
        self.url = url

    def __eg__(self, node: TextNode) -> bool:
        return self.text == node.text and \
            self.type == node.type and \
            self.url == node.url

    def __repr__(self) -> str:
        return f"TextNode({self.text}, {self.type.value}, {self.url})"
