"""Validate a built site and every internal link, including file-mode paths."""
from html.parser import HTMLParser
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
        text=file.read_text(encoding='utf8')
        assert '%%' not in text
        self.feed(text)
        assert self.headings==1 and self.canonical, file
    def handle_starttag(self, tag, attrs):
        d=dict(attrs)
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
pages={file:Document(file) for file in root.rglob('index.html')}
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
