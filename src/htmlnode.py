class HTMLNode():
    def __init__(
            self, tag: str | None=None, value: str| None=None, children: list[HTMLNode]| None=None, props: dict| None=None
            ) -> None:
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError

    def props_to_html(self) -> str:
        if self.props == None or len(self.props) == 0:
            return ""
        else:
            html_string = ""
            for key in self.props:
                html_string += " " + f"{key}={self.props[key]}"
            
            return html_string

    def __repr__(self) -> str:
        return f"tag = {self.tag}\nvalue = {self.value}\nchildren = {self.children}\nprops = {self.props}"