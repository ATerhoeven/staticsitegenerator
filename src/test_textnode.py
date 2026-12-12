import unittest
from textnode import TextNode, TextType, text_node_to_html_node


class TestTextNode(unittest.TestCase):
    def test_eq1(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_neq1(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.ITALIC)
        self.assertNotEqual(node, node2)

    def test_eq2(self):
        node = TextNode("This is a text node", TextType.LINK, url="https://www.boot.dev")
        node2 = TextNode("This is a text node", TextType.LINK, url="https://www.boot.dev")
        self.assertEqual(node, node2)

    def test_neq2(self):
        node = TextNode("This is a text node", TextType.LINK, url="https://www.boot.dev")
        node2 = TextNode("This is a text node", TextType.LINK, url="https://www.youtube.com")
        self.assertNotEqual(node, node2)

    def test_eq3(self):
        node = TextNode("print('hello world')", TextType.CODE)
        node2 = TextNode("print('hello world')", TextType.CODE)
        self.assertEqual(node, node2)

    def test_neq3(self):
        node = TextNode("Hey, how are you?", TextType.PLAIN)
        node2 = TextNode("Yo, I'm fine.", TextType.PLAIN)
        self.assertNotEqual(node, node2)


    def test_plain(self):
        node = TextNode("This is a text node", TextType.PLAIN)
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
        node = TextNode("print('Hello world!')", TextType.CODE)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "code")
        self.assertEqual(html_node.value, "print('Hello world!')")

    def test_link(self):
        node = TextNode("click me!", TextType.LINK, "www.boot.dev")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.value, "click me!")
        self.assertEqual(html_node.props, {"href" : "www.boot.dev"})

    def test_image(self):
        node = TextNode("vacation photo", TextType.IMAGE, "https://drive.google.com/drive/folders/totallylegitfolderadress/vacationphoto.jpg")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, "")
        self.assertEqual(html_node.props, {"src" : "https://drive.google.com/drive/folders/totallylegitfolderadress/vacationphoto.jpg", "alt" : "vacation photo"})

if __name__ == "__main__":
    unittest.main()