from textnode import TextNode, TextType
from htmlnode import HTMLNode

def main():
    textnode = TextNode("This is some anchor text", TextType.LINK, "https://www.boot.dev")
    htmlnode = HTMLNode(props={
    "href": "https://www.google.com",
    "target": "_blank",
})
    print(textnode)
    print(htmlnode)

if __name__ == "__main__":
    main()
