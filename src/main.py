from textnode import TextNode, TextType
from htmlnode import HTMLNode
from leafnode import LeafNode

def main():
    Dummy_Node = TextNode("dummy text", TextType.LINK, "https://www.boot.dev")
    print(Dummy_Node)

    Dummy_HTMLNode = HTMLNode("p", "dummy text", None, {"href": "https://www.google.com"})
    print(Dummy_HTMLNode)

    Dummy_LeafNode = LeafNode("a", "Click me!", {"href": "https://www.google.com"})
    print(Dummy_LeafNode)

    
print("hello world")
main()