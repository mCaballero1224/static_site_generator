import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode


class TestHTMLNode(unittest.TestCase):
    def test_props_to_html(self):
        """Test converting a set of props to valid HTML"""
        # HTML node representing an anchor tag
        node = HTMLNode("a", "hello world", None, {
            "href": "https://www.google.com",
            "target": "_blank",
        })
        expected = ' href="https://www.google.com" target="_blank"'
        self.assertEqual(node.props_to_html(), expected)

    def test_values(self):
        """Test that HTMLNode initialization creates a node with
        expected values"""
        node: HTMLNode = HTMLNode("div", "I wish I could read")
        self.assertEqual(node.tag, "div")
        self.assertEqual(node.value, "I wish I could read")
        self.assertEqual(node.children, None)
        self.assertEqual(node.props, None)

    def test_repr(self):
        """Tests that string representations of HTMLNodes are correct"""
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


class TestLeafNode(unittest.TestCase):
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


class TestParentNode(unittest.TestCase):
    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")


    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    def test_to_html_with_no_children(self):
        parent_node: ParentNode = ParentNode("div", None)
        with self.assertRaises(ValueError):
            parent_node.to_html()

    def test_to_html_with_empty_children(self):
        children: list[HTMLNode] = list()
        parent_node: ParentNode = ParentNode("div", children)
        self.assertEqual(parent_node.to_html(), "<div></div>")

    def test_to_html_with_no_tag(self):
        child_node: LeafNode = LeafNode("p", "hello world")
        parent_node: ParentNode = ParentNode(None, [child_node])
        with self.assertRaises(ValueError):
            parent_node.to_html()

if __name__ == "__main__":
    unittest.main()
