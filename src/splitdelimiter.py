from textnode import TextNode, TextType

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    new_nodes: list[TextNode] = list()
    for node in old_nodes:
        if node.text_type is not TextType.TEXT:
            new_nodes.append(node)
        if node.text.count(delimiter) % 2 != 0:
            raise Exception(f"Invalid markdown syntax")
        split_list: list[str] = node.text.split(sep=delimiter)
        converted_list: list[TextNode] = list()
        for i in range(len(split_list)):
            text = split_list[i]
            if not text:
                continue
            if i % 2 != 0:
                converted_list.append(TextNode(text, text_type))
            else:
                converted_list.append(TextNode(text, TextType.TEXT))
        new_nodes.extend(converted_list)
    return new_nodes
