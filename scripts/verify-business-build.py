"""Check generated business pages, localized metadata and local links."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse, unquote
import xml.etree.ElementTree as ET

DIST = Path(__file__).resolve().parents[1] / 'dist'
FOCUSED = [
    '/diagnostic-ia/', '/fr/diagnostic-ia/', '/es/diagnostic-ia/',
    '/services/', '/fr/services/', '/es/services/',
    '/blog/', '/fr/blog/', '/es/blog/',
    '/fr/blog/identifier-processus-automatisables-ia-pme/',
    '/blog/identifier-processus-automatisables-ia-pme/',
    '/es/blog/identifier-processus-automatisables-ia-pme/',
    '/fr/blog/workflow-metier-ia-prototype/',
    '/blog/workflow-metier-ia-prototype/',
    '/es/blog/workflow-metier-ia-prototype/',
    '/fr/blog/formation-ia-automatisation-developpement-sur-mesure/',
    '/blog/formation-ia-automatisation-developpement-sur-mesure/',
    '/es/blog/formation-ia-automatisation-developpement-sur-mesure/',
    '/fr/blog/claude-code-workflows/', '/blog/claude-code-workflows/',
    '/es/blog/claude-code-workflows/',
]

class Links(HTMLParser):
    def __init__(self):
        super().__init__(); self.anchors=[]; self.canonicals=[]; self.alternates=[]; self.ids=set()
    def handle_starttag(self, tag, attrs):
        data=dict(attrs)
        if data.get('id'): self.ids.add(data['id'])
        if tag=='a' and data.get('href'): self.anchors.append(data['href'])
        if tag=='link' and data.get('rel')=='canonical': self.canonicals.append(data.get('href'))
        if tag=='link' and data.get('rel')=='alternate' and data.get('hreflang'): self.alternates.append((data['hreflang'],data.get('href')))

def html_path(path):
    path=unquote(path)
    if path.endswith('/'): return DIST / path.lstrip('/') / 'index.html'
    return DIST / path.lstrip('/')

errors=[]
for path in FOCUSED:
    file=html_path(path)
    if not file.exists(): errors.append(f'missing page: {path}'); continue
    doc=Links(); doc.feed(file.read_text(encoding='utf-8'))
    expected='https://fullstackchris.dev'+path
    if doc.canonicals != [expected]: errors.append(f'canonical: {path} {doc.canonicals}')
    if '/blog/' in path and any(slug in path for slug in ('identifier-processus-automatisables-ia-pme', 'workflow-metier-ia-prototype', 'formation-ia-automatisation-developpement-sur-mesure')):
        expected_alternates={lang: 'https://fullstackchris.dev'+prefix+'/blog/'+path.rstrip('/').split('/')[-1]+'/' for lang,prefix in (('en',''),('fr','/fr'),('es','/es'))}
        if dict(doc.alternates).get('x-default') != expected_alternates['en'] or any(dict(doc.alternates).get(lang) != url for lang,url in expected_alternates.items()):
            errors.append(f'hreflang triad: {path} {doc.alternates}')
    for lang,url in doc.alternates:
        if lang == 'x-default': continue
        if not url or not html_path(urlparse(url).path).exists(): errors.append(f'hreflang: {path} {lang} {url}')
    for href in doc.anchors:
        url=urlparse(href)
        if url.scheme and url.netloc not in ('fullstackchris.dev','www.fullstackchris.dev'): continue
        if href.startswith(('mailto:','tel:','javascript:')): continue
        target_path=url.path or path
        if not target_path.startswith('/'): continue
        target=html_path(target_path)
        if not target.exists(): errors.append(f'link: {path} → {href}')
        elif url.fragment and target_path==path and url.fragment not in doc.ids: errors.append(f'fragment: {path} → {href}')

sitemaps=list(DIST.glob('sitemap-*.xml'))
if not sitemaps: errors.append('sitemap missing')
else:
    urls=set()
    for file in sitemaps:
        root=ET.parse(file).getroot()
        urls.update(el.text for el in root.iter() if el.tag.endswith('loc') and el.text)
    if not all('https://fullstackchris.dev'+p in urls for p in FOCUSED):
        errors.append('focused pages missing from sitemap')

if errors:
    print('\n'.join(errors)); raise SystemExit(1)
print(f'{len(FOCUSED)} pages: canonicals, hreflang targets, local links and sitemap OK')
