"""Create a review sheet from the twenty optimized subject covers."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'public' / 'blog-covers'
OUT = ROOT / 'docs' / 'blog-cover-contact-sheet.webp'
slugs = sorted({p.stem for p in (ROOT / 'src' / 'content' / 'blog').glob('*/*.mdx')})
if len(slugs) != 20:
    raise SystemExit(f'Expected 20 topics, found {len(slugs)}')

columns, cell_w, cell_h, margin = 4, 324, 218, 20
rows = (len(slugs) + columns - 1) // columns
sheet = Image.new('RGB', (columns * cell_w + 2 * margin, rows * cell_h + 2 * margin), '#111318')
draw = ImageDraw.Draw(sheet)
try:
    font = ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf', 14)
except OSError:
    font = ImageFont.load_default()
for index, slug in enumerate(slugs):
    x = margin + (index % columns) * cell_w
    y = margin + (index // columns) * cell_h
    with Image.open(ASSETS / f'{slug}.webp') as cover:
        sheet.paste(cover.convert('RGB').resize((304, 171)), (x, y))
    label = slug.replace('-', ' ')
    if len(label) > 40:
        label = label[:37] + '…'
    draw.text((x, y + 180), f'{index + 1:02d}  {label}', fill='#d5dee9', font=font)
sheet.save(OUT, 'WEBP', quality=85, method=6)
print(f'{OUT.relative_to(ROOT)}: {sheet.width}x{sheet.height}, {OUT.stat().st_size // 1024} KiB')
