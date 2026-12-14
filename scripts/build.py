"""Build the standalone static guide from the checked-in index. Python 3.9+."""
import argparse, csv, html, json, re, shutil
from pathlib import Path
from urllib.parse import urlsplit
from topics import build_topics
root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument('--offline',action='store_true',help='Keep explicit index.html links in the offline edition')
parser.add_argument('output',type=Path,help='Directory for the generated web files')
args = parser.parse_args()
out = args.output
out.mkdir(exist_ok=True,parents=True)
web=root/'web'
esc=html.escape
def read(name):
    path=root/'data'/name
    rows=json.loads(path.with_suffix('.json').read_text(encoding='utf8'))
    with path.with_suffix('.csv').open(encoding='utf8',newline='') as fh:
        assert list(csv.DictReader(fh))==rows, 'CSV and JSON differ for '+name
    for row in rows:
        for k,v in row.items():
            if k.endswith('_url') and v:
                url=urlsplit(v)
                assert url.scheme=='https' and url.hostname, v
    return rows
methods=sorted(read('methods'),key=lambda x:(-int(x['year']),x['title'].lower()))
bench=read('benchmarks')
urls={r['paper_url'] for r in methods}
assert len(urls)==len(methods)==len({r['title'].casefold() for r in methods})
assert all(b['paper_url'] in urls for b in bench)
schema=json.loads((web/'article.json').read_text())
site=schema['url']
repo=schema['subjectOf']['url']
# The URL is the join key between each study and its curated BibTeX record.
citations = {}
for entry in (root/'data/studies.bib').read_text(encoding='utf8').strip().split('\n\n'):
    key = re.match(r'@\w+\{([a-z0-9]+),', entry)[1]
    url = re.search(r'  url = \{(.+?)\}', entry)[1]
    assert url not in citations and entry.count('{') == entry.count('}')
    citations[url] = {'key': key, 'bib': entry}
assert set(citations) == urls and len({c['key'] for c in citations.values()}) == len(methods)
topics = build_topics(out, methods, bench, schema)
topic_links = ''.join(
    f'<a href="{slug}/index.html"><span>{esc(name)}</span><span aria-hidden="true">↗</span></a>'
    for slug,name,_ in topics
)
locations = [site] + [site+slug+'/' for slug,_,_ in topics]
sitemap = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
sitemap += [f'  <url><loc>{esc(url)}</loc></url>' for url in locations]
(out/'sitemap.xml').write_text('\n'.join(sitemap + ['</urlset>', '']), encoding='utf8')
def inline(data):
    return json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('<', r'\u003c')

def paper(x):
    r={k:esc(v) for k,v in x.items()}
    t=r['supervision_setting']
    assert t in ('inexact','incomplete','inaccurate','indirect')
    code=f'<a href="{r["code_url"]}">Code</a>' if r['code_url'] else ''
    info=''
    for label,key in [('Data','dataset_notes'),('Labels','annotation_budget_notes'),('Evaluation','evaluation_protocol_notes')]:
        if r[key]:
            info+=f'<p><b>{label}</b> · {r[key]}</p>'
    if r['protocol_source_url']:
        info+=f'<a href="{r["protocol_source_url"]}">Protocol source ↗</a>'
    if not info:
        info='This entry is indexed by task and training signal. Check the paper for the dataset, label budget and evaluation setup.'
    return f"""<div class="item"><details><summary>{r['title']}<span class="meta"><b>{r['venue']} · {r['year']}</b><span class="tag {t}">{t.capitalize()}</span><span>{r['task']} · {r['prediction_family']}</span></span></summary><div class="notes">{info}</div></details><div class="links"><label class="pick" hidden><input type="checkbox" aria-label="Select {r['title']}"> Select</label><a href="{r['paper_url']}">Paper ↗</a>{code}</div></div>"""
buttons,groups=[],[]
for name in dict.fromkeys(r['dataset'] for r in bench):
    title=esc(name)
    buttons.append(f'<button class="btn" data-group="{title}">{title}</button>')
    body=f'<div class="group" data-group="{title}"><h3>{title}</h3>'
    rows=[r for r in bench if r['dataset']==name]
    for setting in dict.fromkeys(r['protocol'] for r in rows):
        # Keep separate tables for each label budget.
        group=[r for r in rows if r['protocol']==setting]
        body+=f'<p class="small quiet">{esc(setting)}</p><div class="scroll" tabindex="0" role="region" aria-label="{title} results"><table><thead><tr><th>Method</th><th>Result</th><th>Training labels</th><th>Source</th></tr></thead><tbody>'
        for row in group:
            b={k:esc(v) for k,v in row.items()}
            body+=f"""<tr><td><a href="{b['paper_url']}">{b['method']}</a></td><td>{b['value']} {b['metric']}</td><td>{b['setting'].capitalize()} · {b['task']}</td><td><a href="{b['source_url']}">{b['source']}</a></td></tr>"""
        body+='</tbody></table></div>'
    groups.append(body+'</div>')
strips=[]
for svg,setting,desc in zip((web/'signals.txt').read_text().splitlines(),['inexact','incomplete','inaccurate','indirect'],['One label for an entire clip','Only some frames or AUs labelled','Noisy or conflicting annotations','Text or a related task as a proxy']):
    strips.append(f'<a class="strip" href="?setting={setting}#library">{svg}<span>{setting.capitalize()}<small>{desc}</small></span><b aria-hidden="true">→</b></a>')
def find(term):
    return esc(next(r['paper_url'] for r in methods if term in r['title']))
parts=dict(TITLE=esc(schema['name']),SCHEMA=json.dumps(schema,ensure_ascii=False),SITE=site,REPO=repo,DOI=schema['@id'],COUNT=str(len(methods)),BIB=esc((root/'survey.bib').read_text().strip()),STRIPS=''.join(strips),YEARS=''.join(f'<option>{y}</option>' for y in sorted({r['year'] for r in methods},reverse=True)),PAPERS='\n'.join(paper(r) for r in methods),TABS=''.join(buttons),BENCH=''.join(groups),KS=find('Knowledge-Spreader'),SC=find('Intensity Estimation with Contrastive Learning'),RECOT=find('ReCoT:'),RECORDS=json.dumps(methods,ensure_ascii=False).replace('<',r'\u003c'))
chapters = (root/'guide/walkthrough.md').read_text(encoding='utf8').split('## ')[1:]
parts['TRANSCRIPT'] = ''.join(
    '<h3>'+esc(block.splitlines()[0])+'</h3><p>'+esc(block.split('\n\n')[1])+'</p>'
    for block in chapters
)
parts.update(TOOLS=(web/'tools.html').read_text(), TOPICS=topic_links,
             BIBDATA=inline(citations), BENCHDATA=inline(bench))
result=re.sub(r'%%(\w+)%%',lambda m:parts[m[1]],(web/'template.html').read_text())
(out/'index.html').write_text(result,encoding='utf8')
for path in ['guide/walkthrough.mp4','guide/walkthrough.vtt','guide/poster.jpg','web/tools.css','web/tools.js','web/topics.css','data/studies.bib','web/guide.css','web/guide.js','web/mark.svg','web/preview.png','guide/field-guide.pdf','guide/taxonomy.svg','data/methods.csv','data/benchmarks.csv','survey.bib','survey.ris']:
    shutil.copyfile(root/path,out/Path(path).name)
print(f'{len(methods)} entries and {len(bench)} benchmark values written to {out}')

# The online edition links to canonical folder URLs. The downloadable edition
# keeps file names so links work in a browser without a local server.
if not args.offline:
    for page in out.rglob('index.html'):
        source = page.read_text(encoding='utf8')
        source = re.sub(r'href="((?:[a-z.-]+/)+)index\.html(?=["?#])', r'href="\1', source)
        page.write_text(source, encoding='utf8')
