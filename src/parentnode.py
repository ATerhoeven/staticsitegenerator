from htmlnode import HTMLNode

class ParentNode(HTMLNode):

    def __init__(self, tag: str, children: list[HTMLNode], props: dict| None=None
            ) -> None:
        super().__init__(tag, None, children, props)

    def to_html(self):
        if self.tag == None:
            raise ValueError("missing/non html tag")

        if self.children == None or len(self.children) == 0:
            raise ValueError("no childrennodes detected")
        
        html_string = ""

        for child in self.children:
            html_string += child.to_html()

        return f"<{self.tag}>{html_string}</{self.tag}>"
    