from enum import Enum

class TextType(Enum):
    TEXT = "text"
    BOLD_TEXT = "bold" # **bold**
    ITALIC_TEXT = "italic" # _earth_
    CODE = "code" # `code`
    LINK = "link" # [anchor text](url)
    IMAGE = "image" # ![alt text](url)"

class TextNode:
    def __init__(self, text, text_type, url_=None):
        self.text = text
        self.text_type = text_type
        self.url_ = url_

    def __eq__(self, other):
        if not isinstance(other, TextNode):
            return False
        
        return (self.text == other.text and 
        self.text_type == other.text_type and 
        self.url_ == other.url_)
    
    def __repr__(self):
        return f"TextNode({self.text}, {self.text_type.value}, {self.url_})"
