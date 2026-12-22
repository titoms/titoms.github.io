"""Generate small, text-free editorial SVG covers; review output before publishing."""
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "public" / "blog-covers"
OUT.mkdir(exist_ok=True)

COLORS = {"process-map": ("#163943", "#6ac8c7"), "workflow-prototype": ("#28304d", "#a9b5fb"), "approach-choice": ("#3e3228", "#e5b97b"), "claude-workflows": ("#302c4b", "#b3a5f2"), "local-ai-tauri": ("#193d3b", "#7bdfc9"), "mvp-cost": ("#253747", "#82c4ef")}

def rect(x, y, w, h, color, rx=10, stroke="none"):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{color}" stroke="{stroke}" stroke-width="2"/>'

def line(points, color, dash=""):
    return f'<polyline points="{points}" fill="none" stroke="{color}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" {f"stroke-dasharray={chr(34)}{dash}{chr(34)}" if dash else ""}/>'

def dot(x, y, color, r=5):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>'

def art(kind, bg, accent):
    dim = '#637486'
    card = '#202c3b'
    if kind == 'process-map':
        return ''.join([rect(70, 84, 150, 88, card, 14, accent), rect(368, 84, 190, 88, card, 14, accent), rect(220, 230, 200, 74, card, 14, accent), line('220,128 368,128', accent), line('150,172 150,268 220,268', dim, '7 7'), line('470,172 470,268 420,268', dim, '7 7'), dot(294,128,accent), dot(150,268,accent), dot(470,268,accent), rect(95,108,76,8,accent,4), rect(95,128,98,6,dim,3),rect(396,108,91,8,accent,4),rect(396,128,128,6,dim,3),rect(251,253,115,8,accent,4)])
    if kind == 'workflow-prototype':
        nodes = [rect(50+i*109,133,91,94,card,12,accent if i in (2,4) else dim) for i in range(5)]
        links = [line(f'{141+i*109},180 {159+i*109},180',accent) for i in range(4)]
        bars = [rect(69+i*109,156,52,7,accent,3)+rect(69+i*109,177,36,6,dim,3) for i in range(5)]
        return ''.join(nodes+links+bars+[line('320,227 320,283 420,283 420,227',accent,'6 6'),dot(320,283,accent),dot(420,283,accent)])
    if kind == 'approach-choice':
        return ''.join([rect(228,47,184,80,card,13,accent),line('320,127 320,174 114,174 114,211',accent),line('320,174 320,211',accent),line('320,174 526,174 526,211',accent),rect(43,211,142,88,card,13,accent),rect(249,211,142,88,card,13,accent),rect(455,211,142,88,card,13,accent),rect(257,70,126,9,accent,4),rect(266,90,110,6,dim,3)]+[rect(x,235,84,8,accent,4)+rect(x,255,60,6,dim,3) for x in (72,278,484)])
    if kind == 'claude-workflows':
        return ''.join([rect(53,76,170,208,card,14,accent),rect(282,76,130,80,card,14,dim),rect(467,76,120,80,card,14,dim),rect(282,204,130,80,card,14,accent),rect(467,204,120,80,card,14,accent),line('223,128 282,116',accent),line('412,116 467,116',accent),line('223,230 282,244',accent),line('412,244 467,244',accent),rect(76,107,105,8,accent,4),rect(76,129,75,6,dim,3),rect(76,152,116,6,dim,3),rect(76,175,88,6,dim,3),dot(331,116,accent,10),dot(517,116,accent,10),dot(331,244,accent,10),dot(517,244,accent,10)])
    if kind == 'local-ai-tauri':
        return ''.join([rect(84,58,472,244,card,16,accent),rect(84,58,472,33,'#2d4250',16),dot(107,75,accent,5),dot(124,75,dim,5),dot(141,75,dim,5),rect(110,116,178,150,'#1b303a',12),rect(315,116,212,150,'#1b303a',12),line('288,191 315,191',accent),rect(132,140,111,8,accent,4),rect(132,166,91,6,dim,3),rect(132,186,126,6,dim,3),rect(132,206,74,6,dim,3),dot(421,183,accent,36),dot(421,183,'#1b303a',21),dot(421,183,accent,7)])
    return ''.join([rect(80,67,480,226,card,16,accent),line('112,253 214,215 313,230 419,151 519,111',accent),dot(214,215,accent),dot(313,230,accent),dot(419,151,accent),rect(112,111,125,8,accent,4),rect(112,133,90,6,dim,3),rect(112,155,108,6,dim,3),line('112,253 519,253',dim),line('112,253 112,101',dim)])

for name, (bg, accent) in COLORS.items():
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360" role="img" aria-hidden="true"><defs><linearGradient id="g" x2="1" y2="1"><stop stop-color="{bg}"/><stop offset="1" stop-color="#111620"/></linearGradient><pattern id="grid" width="30" height="30" patternUnits="userSpaceOnUse"><path d="M30 0H0V30" fill="none" stroke="#ffffff" stroke-opacity=".045"/></pattern></defs><rect width="640" height="360" fill="url(#g)"/><rect width="640" height="360" fill="url(#grid)"/><circle cx="566" cy="46" r="130" fill="{accent}" opacity=".055"/>{art(name,bg,accent)}</svg>'''
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')
