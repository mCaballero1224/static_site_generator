import unittest
from textnode import TextNode, TextType, text_node_to_html_node


class TestTextNode(unittest.TestCase):
    """Test the TextNode class __eq__ method"""
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)


    def test_eq_default_url(self):
        """Tests that a node with the default url parameter
            compares correctly to one with 'None' explicitly
            defined."""
        node = TextNode("This is a text node", TextType.BOLD, None)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)


    def test_eq_different_type(self):
        """Tests that nodes with different TextType values 
        return False when compared."""
        node = TextNode("This is a text node", TextType.ITALIC)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertNotEqual(node, node2)


    def test_eq_different_text(self):
        """Tests that nodes with different text values 
        return False when compared."""
        node = TextNode("This is a text node with extra text",
                        TextType.ITALIC)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertNotEqual(node, node2)


    def test_eq_different_url(self):
        """Tests that nodes with different url values 
        return False when compared."""
        node = TextNode("This is a text node with extra text",
                        TextType.TEXT,
                        "https://google.com")
        node2 = TextNode("This is a text node",
                         TextType.TEXT,
                        "https://google.com")
        self.assertNotEqual(node, node2)

    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

    def test_italic(self):
        node = TextNode("This is an italic text node", TextType.ITALIC)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "i")
        self.assertEqual(html_node.value, "This is an italic text node")

    def test_bold(self):
        node = TextNode("This is a bold text node", TextType.BOLD)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "b")
        self.assertEqual(html_node.value, "This is a bold text node")

    def test_code(self):
        node = TextNode("This is a code text node", TextType.CODE)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "code")
        self.assertEqual(html_node.value, "This is a code text node")

    def test_link(self):
        node = TextNode("This is a link text node", TextType.LINK, 
                        "https://www.google.com")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.value, "This is a link text node")
        self.assertEqual(html_node.props, { "href": node.url })

    def test_image(self):
        node = TextNode("This is an image text node", TextType.IMAGE, 
                        "https://www.w3schools.com/images/w3schools_green.jpg")

        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.props, {
            "src": node.url,
            "alt": node.text
        })

    def test_link_no_url(self):
        node = TextNode("This is a link node with no url", TextType.LINK)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.value, "This is a link node with no url")
        self.assertEqual(html_node.props, { "href": "" })

    def test_image_no_src(self):
        node = TextNode("This is an image text node with no src", TextType.IMAGE)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.props, {
            "src": "",
            "alt": node.text
        })


if __name__ == "__main__":
    unittest.main()
