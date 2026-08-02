import unittest
from htmlnode import HTMLNode


class TestTextNode(unittest.TestCase):
    def test_props_to_html_anchor(self):
        # HTML node representing an anchor tag
        node = HTMLNode("a", "hello world", None, {
            "href": "https://www.google.com",
            "target": "_blank",
        })
        expected = 'href="https://www.google.com" target="_blank"'
        self.assertEqual(node.props_to_html(), expected)

    def test_values(self):
        node: HTMLNode = HTMLNode("div", "I wish I could read")
        self.assertEqual(node.tag, "div")
        self.assertEqual(node.value, "I wish I could read")
        self.assertEqual(node.children, None)
        self.assertEqual(node.props, None)

    def test_repr(self):
        node: HTMLNode = HTMLNode(
            "p",
            "What a wonderful world",
            None,
            {"class": "primary"}
        )
        self.assertEqual(
            node.__repr__(),
            "HTMLNode(p, What a wonderful world, children: None, {'class': 'primary'})",
        )

if __name__ == "__main__":
    unittest.main()
