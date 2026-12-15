#!/usr/bin/env python3
"""Synchronize the home page, notes, citations, metadata, sitemap and 404 URLs."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import re
from urllib.parse import urlsplit
from site_utils import ROOT, SURVEY_PAGE, SURVEY_BIB, SURVEY_PDF, configured_url, normalize_url

FILES=('index.html','404.html','research.html','publications.html','notes.html','contact.html',
       SURVEY_PAGE,SURVEY_BIB,'robots.txt','sitemap.xml')

def check_site_url(root: Path=ROOT) -> list[str]:
    base=configured_url(root)
    expected={
        'index.html':[
            f'<link rel="canonical" href="{base}">',
            f'<meta property="og:url" content="{base}">',
            f'"@id": "{base}#website"',f'"@id": "{base}#person"',
            f'"contentUrl": "{base}assets/papers/FOAM_ICML2026.pdf"',
            f'<meta property="og:image" content="{base}assets/og-card.png">',
            f'<meta name="twitter:image" content="{base}assets/og-card.png">',
        ],
        '404.html':[f'href="{urlsplit(base).path}styles.css"', f'src="{urlsplit(base).path}common.js"', f'href="{urlsplit(base).path}index.html"'],
        'robots.txt':[f'Sitemap: {base}sitemap.xml'],
        'sitemap.xml':[f'<loc>{base}{name}</loc>' for name in ('','notes.html',SURVEY_PAGE)],
    }
    for name,fragment in [('research','research'),('publications','foam'),('contact','about')]:
        expected[name+'.html']=[f'<link rel="canonical" href="{base}#{fragment}">']
    for name in ('notes.html',SURVEY_PAGE):
        expected[name]=[
            f'<link rel="canonical" href="{base}{name}">',
            f'<meta property="og:url" content="{base}{name}">',
            f'<meta property="og:image" content="{base}assets/og-card.png">',
            f'<meta name="twitter:image" content="{base}assets/og-card.png">',
        ]
    expected[SURVEY_PAGE].append(f'<meta name="citation_pdf_url" content="{base}{SURVEY_PDF}">')
    issues=[]
    for name,needles in expected.items():
        text=(root/name).read_text(encoding='utf-8')
        for needle in needles:
            if needle not in text: issues.append(f'{name}: missing expected value {needle}')
    article=(root/SURVEY_PAGE).read_text(encoding='utf-8')
    metadata=re.search(r'<script type="application/ld\+json">(.*?)</script>',article,re.S)
    data=json.loads(metadata[1]) if metadata else {}
    if data.get('url')!=base+SURVEY_PAGE or data.get('encoding',{}).get('contentUrl')!=base+SURVEY_PDF:
        issues.append(f'{SURVEY_PAGE}: inconsistent article or PDF URL in JSON-LD')
    citation=(root/SURVEY_BIB).read_text(encoding='utf-8').strip()
    if not re.search(r'\burl\s*=\s*\{'+re.escape(base+SURVEY_PAGE)+r'\}',citation,re.I):
        issues.append(f'{SURVEY_BIB}: inconsistent article URL')
    if citation not in article:
        issues.append(f'{SURVEY_PAGE}: inline BibTeX differs from the download')
    return issues

def update_site_url(root: Path,new_url: str) -> list[str]:
    new=normalize_url(new_url)
    old=configured_url(root)
    # Read and prepare every change before writing anything.
    pending={}
    for name in FILES:
        path=root/name
        text=path.read_text(encoding='utf-8').replace(old,new)
        if name=='404.html':
            text=re.sub(r'(href|src)="'+re.escape(urlsplit(old).path), lambda match: match[1]+'="'+urlsplit(new).path, text)
        pending[path]=text
    config=json.loads((root/'site.config.json').read_text(encoding='utf-8'))
    config['url']=new
    pending[root/'site.config.json']=json.dumps(config,indent=2)+'\n'
    changed=[]
    for path,text in pending.items():
        if text!=path.read_text(encoding='utf-8'):
            # Atomic replacement per file; review the resulting git diff as usual.
            temporary=path.with_name(path.name+'.tmp')
            temporary.write_text(text,encoding='utf-8')
            temporary.replace(path)
            changed.append(path.relative_to(root).as_posix())
    return changed

def main() -> int:
    parser=argparse.ArgumentParser(description=__doc__)
    group=parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--url',help='New HTTPS website base; trailing slash is normalized')
    group.add_argument('--check',action='store_true',help='Check the ready-to-serve files against site.config.json')
    args=parser.parse_args()
    try:
        if args.url:
            changed=update_site_url(ROOT,args.url)
            print('Updated: '+(', '.join(changed) or 'already consistent'))
        problems=check_site_url(ROOT)
        if problems:
            print('\n'.join(problems))
            return 1
        print('Site URL is consistent: '+configured_url(ROOT))
        return 0
    except (ValueError,OSError,KeyError) as error:
        parser.exit(2,f'Configuration error: {error}\n')

if __name__=='__main__':raise SystemExit(main())
