"""解析 WebView HTML DOM，提取关键元素的 CSS 选择器"""
from html.parser import HTMLParser
import sys

class ElementExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.elements = []
        self.depth = 0
    
    def handle_starttag(self, tag, attrs):
        self.depth += 1
        attr_dict = dict(attrs)
        cls = attr_dict.get('class', '')
        text_content = ''
        # 只关注有意义的class
        keywords = ['package', 'swiper', 'btn', 'button', 'pay', 'confirm', 
                     'dialog', 'close', 'order', 'popup', 'modal', 'overlay',
                     'tab', 'container', 'header', 'price', 'select']
        if cls:
            for kw in keywords:
                if kw in cls.lower():
                    self.elements.append({
                        'tag': tag,
                        'class': cls,
                        'id': attr_dict.get('id', ''),
                        'depth': self.depth
                    })
                    break
    
    def handle_endtag(self, tag):
        self.depth -= 1

with open(sys.argv[1], 'r', encoding='utf-8') as f:
    html = f.read()

parser = ElementExtractor()
parser.feed(html)

seen = set()
for elem in parser.elements:
    key = f"{elem['tag']}.{elem['class']}"
    if key not in seen:
        seen.add(key)
        print(f"<{elem['tag']}> class=\"{elem['class']}\" id=\"{elem['id']}\"")
