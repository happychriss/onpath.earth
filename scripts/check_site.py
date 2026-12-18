#!/usr/bin/env python3
"""Check generated routes, links/anchors, translations and local resources."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET
import json, sys
ROOT=Path(__file__).resolve().parents[1]
D=ROOT/'dist'
class Page(HTMLParser):
    def __init__(self,text):
        super().__init__();self.links=[];self.assets=[];self.ids=set();self.h1=0;self.lang='';self.languages=set();self.meta={};self.canonicals=[];self.feed(text)
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='html':self.lang=a.get('lang','')
        if tag=='h1':self.h1+=1
        if 'id' in a:self.ids.add(a['id'])
        if 'href' in a:self.links.append(a['href'])
        if tag in ['script','img'] and 'src' in a:self.assets.append(a['src'])
        if tag=='link' and a.get('rel')=='stylesheet':self.assets.append(a['href'])
        if tag=='link' and a.get('rel')=='alternate':self.languages.add(a.get('hreflang'))
        if tag=='link' and a.get('rel')=='canonical':self.canonicals.append(a.get('href'))
        if tag=='meta':self.meta[a.get('name',a.get('property',''))]=a.get('content','')
pages={p:Page(p.read_text()) for p in D.rglob('*.html')}
errors=[]
origin=json.loads((ROOT/'site-config.json').read_text())['origin'].rstrip('/')
robots=(D/'robots.txt').read_text()
review='Disallow: /' in robots
expected_sitemap=set()
# English-only pages: the German address names the English page as canonical and is left out of the sitemap.
english_only={'de/unter-der-haube/index.html':'under-the-hood/index.html','under-the-hood/index.html':'under-the-hood/index.html'}
for p,page in pages.items():
    if page.h1!=1:errors.append(f'{p}: expected one h1')
    if page.lang not in ['de','en']:errors.append(f'{p}: missing language')
    relative=p.relative_to(D).as_posix()
    if page.languages!=({'en','x-default'} if relative in english_only else {'de','en','x-default'}):errors.append(f'{p}: missing translation metadata')
    is_error=relative in ['404.html','404/index.html','de/404/index.html']
    if review or is_error:
        if 'noindex' not in page.meta.get('robots',''):errors.append(f'{p}: missing noindex')
    elif 'noindex' in page.meta.get('robots',''):errors.append(f'{p}: release page blocks indexing')
    if not is_error:
        url=origin+'/'+relative.removesuffix('index.html')
        canonical=origin+'/'+english_only.get(relative,relative).removesuffix('index.html')
        expected_sitemap.add(canonical)
        if page.canonicals!=[canonical]:errors.append(f'{p}: incorrect canonical URL')
        if any('?lang=' in link for link in page.links):errors.append(f'{p}: language switch links to a redirect')
        if page.meta.get('og:url')!=url:errors.append(f'{p}: incorrect sharing URL')
        for key in ['description','og:title','og:description','og:image','og:image:alt','twitter:card']:
            if not page.meta.get(key):errors.append(f'{p}: missing {key}')
        image=urlsplit(page.meta.get('og:image',''))
        if image.netloc!=urlsplit(origin).netloc or not (D/image.path.lstrip('/')).is_file():errors.append(f'{p}: missing local sharing image')
    for asset in page.assets:
        if asset.startswith(('http:','https:','//')):errors.append(f'{p}: remote resource {asset}')
    for link in page.links+page.assets:
        parts=urlsplit(link)
        if parts.scheme or parts.netloc:continue
        if parts.path:
            target=D/parts.path.lstrip('/') if parts.path.startswith('/') else p.parent/parts.path
            if parts.path.endswith('/'):target=target/'index.html'
        else:target=p
        if not target.exists():errors.append(f'{p}: missing target {link}')
        elif parts.fragment and target in pages and parts.fragment not in pages[target].ids:
            errors.append(f'{p}: missing anchor {link}')
headers=(D/'_headers').read_text()
if review:
    if (D/'sitemap.xml').exists():errors.append('Review build retains a release sitemap')
    if 'X-Robots-Tag: noindex' not in headers:errors.append('Review build lacks the indexing header')
else:
    if 'noindex' in headers:errors.append('Release headers block indexing')
    if 'Sitemap: '+origin+'/sitemap.xml' not in robots:errors.append('robots.txt lacks the sitemap URL')
    try:
        sitemap=ET.parse(D/'sitemap.xml')
        ns={'s':'http://www.sitemaps.org/schemas/sitemap/0.9','x':'http://www.w3.org/1999/xhtml'}
        urls=[e.text for e in sitemap.findall('s:url/s:loc',ns)]
        if set(urls)!=expected_sitemap or len(urls)!=len(set(urls)):errors.append('Sitemap does not match indexable pages')
        for entry in sitemap.findall('s:url',ns):
            alternates=entry.findall('x:link',ns)
            loc=entry.find('s:loc',ns).text
            wanted={'en','x-default'} if loc==origin+'/under-the-hood/' else {'de','en','x-default'}
            if {e.get('hreflang') for e in alternates}!=wanted:errors.append('Sitemap entry lacks language alternatives')
            if any(e.get('href') not in expected_sitemap for e in alternates):errors.append('Sitemap language alternative points to an excluded page')
    except (OSError,ET.ParseError) as error:errors.append('Invalid or missing sitemap: '+str(error))
if errors:
    print('\n'.join(errors));sys.exit(1)
print(f'PASS: {len(pages)} HTML documents, internal links/anchors, bilingual metadata and local resources')
