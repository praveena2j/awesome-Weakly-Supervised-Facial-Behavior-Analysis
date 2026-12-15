"""Validate a built site and every internal link, including file-mode paths."""
from datetime import datetime
from html.parser import HTMLParser
import json
from pathlib import Path
from urllib.parse import urlsplit, unquote
from xml.etree.ElementTree import parse
import sys
root=Path(sys.argv[1]).resolve()
class Document(HTMLParser):
    def __init__(self, file):
        super().__init__()
        self.ids=set()
        self.links=[]
        self.headings=0
        self.canonical=None
        self.in_json_ld=False
        self.videos=0
        text=file.read_text(encoding='utf8')
        assert '%%' not in text
        self.feed(text)
        assert self.headings==1 and self.canonical, file
    def handle_starttag(self, tag, attrs):
        d=dict(attrs)
        if tag=='script':
            self.in_json_ld=d.get('type')=='application/ld+json'
        if 'id' in d:
            assert d['id'] not in self.ids, d['id']
            self.ids.add(d['id'])
        if tag=='h1':
            self.headings+=1
        if tag=='link' and d.get('rel')=='canonical':
            self.canonical=d['href']
        for k in ['href','src','poster']:
            if k in d and not urlsplit(d[k]).scheme:
                self.links.append(urlsplit(d[k]))
    def handle_endtag(self, tag):
        if tag=='script':
            self.in_json_ld=False
    def handle_data(self, data):
        if not self.in_json_ld:
            return
        item=json.loads(data)
        if item.get('@type')=='VideoObject':
            value=item['uploadDate']
            stamp=datetime.fromisoformat(value.replace('Z','+00:00'))
            assert 'T' in value and stamp.utcoffset() is not None, (
                'VideoObject.uploadDate must include a time and timezone', value)
            self.videos+=1
pages={file:Document(file) for file in root.rglob('index.html')}
assert pages[root/'index.html'].videos==1, 'Expected one walkthrough VideoObject'
sitemap={x.text for x in parse(root/'sitemap.xml').iterfind('.//{*}loc')}
assert {p.canonical for p in pages.values()}==sitemap and len(sitemap)==len(pages)
for file,page in pages.items():
    for link in page.links:
        target=(file.parent/unquote(link.path)).resolve() if link.path else file
        if target.is_dir():
            target=target/'index.html'
        assert target.is_file() and root in target.parents,(file,link)
        if link.fragment:
            assert link.fragment in pages[target].ids,(file,link)
print(len(pages),'pages and',sum(len(p.links) for p in pages.values()),'internal references passed')
