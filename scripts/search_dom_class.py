"""搜索 HTML DOM 中 class 包含指定关键词的元素及其子元素"""
from html.parser import HTMLParser
import sys

class ClassSearchParser(HTMLParser):
    def __init__(self, keyword):
        super().__init__()
        self.keyword = keyword
        self.capturing = False
        self.depth = 0
        self.capture_depth = 0
        self.results = []
    
    def handle_starttag(self, tag, attrs):
        self.depth += 1
        attr_dict = dict(attrs)
        cls = attr_dict.get('class', '')
        
        if self.keyword in cls:
            self.capturing = True
            self.capture_depth = self.depth
        
        if self.capturing:
            self.results.append(f"{'  ' * (self.depth - self.capture_depth)}<{tag} class=\"{cls}\" id=\"{attr_dict.get('id', '')}\" type=\"{attr_dict.get('type', '')}\" role=\"{attr_dict.get('role', '')}\" aria-checked=\"{attr_dict.get('aria-checked', '')}\">")
    
    def handle_data(self, data):
        if self.capturing and data.strip():
            indent = '  ' * max(0, self.depth - self.capture_depth)
            self.results.append(f"{indent}  TEXT: {data.strip()[:200]}")
    
    def handle_endtag(self, tag):
        if self.capturing and self.depth <= self.capture_depth:
            self.capturing = False
        self.depth -= 1

with open(sys.argv[1], 'r', encoding='utf-8') as f:
    html = f.read()

keyword = sys.argv[2]
parser = ClassSearchParser(keyword)
parser.feed(html)

for r in parser.results:
    print(r)
