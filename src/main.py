from textnode import TextNode, TextType
from htmlnode import HTMLNode

def main():
    Dummy_Node = TextNode("dummy text", TextType.LINK, "https://www.boot.dev")
    print(Dummy_Node)

    Dummy_HTMLNode = HTMLNode("p", "dummy text", None, {"href": "https://www.google.com"})
    print(Dummy_HTMLNode)

    
print("hello world")
main()