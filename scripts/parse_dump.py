"""解析 UI dump XML 文件，查找指定关键词的元素"""
import xml.etree.ElementTree as ET
import sys

def parse_dump(xml_file, keywords=None):
    tree = ET.parse(xml_file)
    root = tree.getroot()
    for elem in root.iter():
        text = elem.get('text', '')
        rid = elem.get('resource-id', '')
        desc = elem.get('content-desc', '')
        cls = elem.get('class', '')
        bounds = elem.get('bounds', '')
        clickable = elem.get('clickable', '')
        
        if keywords:
            match = False
            for kw in keywords:
                if kw in text or kw in rid or kw in desc:
                    match = True
                    break
            if not match:
                continue
        
        print(f"text=[{text}] rid=[{rid}] desc=[{desc}] class=[{cls}] bounds=[{bounds}] clickable=[{clickable}]")

if __name__ == '__main__':
    xml_file = sys.argv[1]
    keywords = sys.argv[2:] if len(sys.argv) > 2 else None
    parse_dump(xml_file, keywords)
