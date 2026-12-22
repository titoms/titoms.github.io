"""Assign one subject cover per article slug across available translations."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / 'src' / 'content' / 'blog'
ASSETS = ROOT / 'public' / 'blog-covers'

for article in sorted(CONTENT.glob('*/*.mdx')):
    cover = f'/blog-covers/{article.stem}.webp'
    if not (ASSETS / f'{article.stem}.webp').exists():
        raise SystemExit(f'Missing cover for {article}')
    text = article.read_text(encoding='utf-8')
    if not text.startswith('---\n'):
        raise SystemExit(f'Invalid frontmatter in {article}')
    front, body = text[4:].split('\n---', 1)
    if re.search(r'^coverImage:', front, re.M):
        front = re.sub(r'^coverImage:.*$', f'coverImage: "{cover}"', front, count=1, flags=re.M)
    else:
        front += f'\ncoverImage: "{cover}"'
    article.write_text(f'---\n{front}\n---{body}', encoding='utf-8')
print('Assigned topic covers to all localized blog entries')
