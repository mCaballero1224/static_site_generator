import unittest
from textnode import TextNode, TextType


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


if __name__ == "__main__":
    unittest.main()
