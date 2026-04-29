"""搜索 HTML DOM 中包含指定文本的元素"""
from html.parser import HTMLParser
import sys

class TextSearchParser(HTMLParser):
    def __init__(self, keyword):
        super().__init__()
        self.keyword = keyword
        self.current_tag = None
        self.current_attrs = {}
        self.results = []
        self.tag_stack = []
    
    def handle_starttag(self, tag, attrs):
        attr_dict = dict(attrs)
        self.tag_stack.append((tag, attr_dict))
        self.current_tag = tag
        self.current_attrs = attr_dict
    
    def handle_endtag(self, tag):
        if self.tag_stack:
            self.tag_stack.pop()
    
    def handle_data(self, data):
        if self.keyword.lower() in data.lower():
            # 找到包含关键词的文本，输出当前标签和父标签信息
            if self.tag_stack:
                tag, attrs = self.tag_stack[-1]
                cls = attrs.get('class', '')
                tid = attrs.get('id', '')
                self.results.append(f"<{tag}> class=\"{cls}\" id=\"{tid}\" text=\"{data.strip()[:100]}\"")
                # 也输出父标签
                if len(self.tag_stack) >= 2:
                    ptag, pattrs = self.tag_stack[-2]
                    pcls = pattrs.get('class', '')
                    pid = pattrs.get('id', '')
                    self.results.append(f"  parent: <{ptag}> class=\"{pcls}\" id=\"{pid}\"")
                if len(self.tag_stack) >= 3:
                    gptag, gpattrs = self.tag_stack[-3]
                    gpcls = gpattrs.get('class', '')
                    gpid = gpattrs.get('id', '')
                    self.results.append(f"  grandparent: <{gptag}> class=\"{gpcls}\" id=\"{gpid}\"")

with open(sys.argv[1], 'r', encoding='utf-8') as f:
    html = f.read()

keyword = sys.argv[2]
parser = TextSearchParser(keyword)
parser.feed(html)

for r in parser.results:
    print(r)
