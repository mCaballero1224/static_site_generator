import unittest
from htmlnode import LeafNode


class TestTextNode(unittest.TestCase):
    def test_props_to_html(self):
        # HTML node representing an anchor tag
        node: LeafNode = LeafNode("a", "hello world", {
            "href": "https://www.google.com",
            "target": "_blank",
        })
        expected = ' href="https://www.google.com" target="_blank"'
        self.assertEqual(node.props_to_html(), expected)

    def test_values(self):
        node: LeafNode = LeafNode("b", "I really wish I could read")
        self.assertEqual(node.tag, "b")
        self.assertEqual(node.value, "I really wish I could read")
        self.assertEqual(node.props, None)

    def test_repr(self):
        node: LeafNode = LeafNode(
            "p",
            "What a wonderful world",
            {"class": "primary"}
        )
        self.assertEqual(
            node.__repr__(),
            "LeafNode(p, What a wonderful world, {'class': 'primary'})",
        )

if __name__ == "__main__":
    unittest.main()
