import unittest
from leafnode import LeafNode

class TestLeafNode (unittest.TestCase):

    def test_eq1(self):
        node1 = LeafNode("p", "Hello, world!")
        self.assertEqual(node1.to_html(), "<p>Hello, world!</p>")

    def test_eq2(self):
        node1 = LeafNode("a", "Click me!", {"href": "https://www.google.com"})
        self.assertEqual(node1.to_html(), "<a href=https://www.google.com>Click me!</a>")

    def test_eq3(self):
        node1 = LeafNode("head", "<meta charset='utf-8' /><title>Titel der Seite</title><meta name='viewport' content='width=device-width,initial-scale=1.0,minimum-scale=1.0'>")
        self.assertEqual(node1.to_html(), "<head><meta charset='utf-8' /><title>Titel der Seite</title><meta name='viewport' content='width=device-width,initial-scale=1.0,minimum-scale=1.0'></head>")

    def test_neq1(self):
        node1 = LeafNode("p", "Hello, world!")
        self.assertNotEqual(node1.to_html(), "<p>hello, World!</p>")

    def test_neq2(self):
        node1 = LeafNode("a", "Click me!", {"href": "https://www.google.com"})
        self.assertNotEqual(node1.to_html(), "<a href=https://www.boot.dev>Click me!</a>")