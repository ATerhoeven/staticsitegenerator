import unittest
from parentnode import ParentNode
from leafnode import LeafNode

class TestParentNode(unittest.TestCase):

    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_multiple_children(self):
        child1_node = LeafNode("span", "child1")
        child2_node = LeafNode(None, "child2")
        child3_node = LeafNode("p", "child3")
        child4_node = LeafNode("i", "child4")
        child5_node = LeafNode("b", "child5")
        parent_node = ParentNode("div", [child1_node,
                                         child2_node,
                                         child3_node,
                                         child4_node,
                                         child5_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child1</span>child2<p>child3</p><i>child4</i><b>child5</b></div>")


    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    def test_to_html_with_grandchildren_grandparent(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        grandparent_node = ParentNode("p", [parent_node])
        self.assertEqual(
            grandparent_node.to_html(),
            "<p><div><span><b>grandchild</b></span></div></p>",
        )

    #testing for Valueerror with None or empty children list
    def test_to_html_no_children(self):
        parent_node = ParentNode("p", [])
        with self.assertRaises(ValueError):
            parent_node.to_html()
