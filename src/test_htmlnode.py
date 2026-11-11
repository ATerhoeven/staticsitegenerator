import unittest
from htmlnode import HTMLNode

class TestHTMLNode (unittest.TestCase):

    def test_eq1(self):
        node1 = HTMLNode("p", "this is a paragraph", None, {"color": "#112233"})
        node2 = HTMLNode("p", "this is a paragraph", None, {"color": "#112233"})
        self.assertEqual(node1.props_to_html(), node2.props_to_html())

    def test_eq2(self):
        node1 = HTMLNode("p", "this is a paragraph")
        node2 = HTMLNode("p", "this is a paragraph")
        self.assertEqual(node1.props_to_html(), node2.props_to_html())

    def test_eq3(self):
        node1 = HTMLNode(None, "raw text")
        node2 = HTMLNode("p", "this is a paragraph")
        self.assertEqual(node1.props_to_html(), node2.props_to_html())

    def test_neq1(self):
        node1 = HTMLNode("p", "this is a paragraph", None, {"color": "#112233"})
        node2 = HTMLNode("p", "this is a paragraph", None, {"color": "#253647"})
        self.assertNotEqual(node1.props_to_html(), node2.props_to_html())

    def test_neq2(self):
        node1 = HTMLNode("p", "this is a paragraph", None, {"color": "#112233"})
        node2 = HTMLNode("p", "this is a paragraph", None, {"color": "#112233", "href": "https://www.boot.dev"})
        self.assertNotEqual(node1.props_to_html(), node2.props_to_html())