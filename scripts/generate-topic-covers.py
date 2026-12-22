"""Generate text-free, subject-specific SVG source art for blog covers."""
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / 'public' / 'blog-covers'
OUT.mkdir(exist_ok=True)

def rect(x,y,w,h,fill='#202a37',stroke='#536378',r=12):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'
def path(d,stroke='#a78bfa',width=3,dash=''):
    return f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round" {f"stroke-dasharray={chr(34)}{dash}{chr(34)}" if dash else ""}/>'
def circle(x,y,r,fill='#a78bfa'):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"/>'
def bars(x,y,widths,color='#a78bfa'):
    return ''.join(rect(x,y+i*20,w,7,color,color,3) for i,w in enumerate(widths))

def clarity(a):
    return rect(66,122,126,116,stroke=a)+rect(260,60,130,86,stroke=a)+rect(260,214,130,86,stroke=a)+rect(458,122,126,116,stroke=a)+path('M192 180H222V103H260 M222 180V257H260 M390 103H426V180H458 M390 257H426V180',a)+bars(90,148,[78,53,64],a)+bars(284,86,[80,52],a)+bars(284,240,[75,54],a)+bars(482,148,[78,53,64],a)
def security(a):
    return rect(84,70,200,220,stroke=a)+bars(112,105,[126,99,113,79],a)+''.join(circle(246,108+i*40,6,a) for i in range(4))+path('M284 180H345',a)+path('M438 70L535 111V203C535 257 488 291 438 309C388 291 341 257 341 203V111Z',a,4)+path('M396 191L425 220L481 157',a,8)
def audit(a):
    return rect(72,73,262,210,stroke=a)+bars(99,101,[168,133,190,103],a)+rect(384,99,151,68,stroke=a)+rect(384,193,151,68,stroke=a)+path('M334 130H384 M334 229H384',a)+circle(414,133,13,a)+path('M409 133L413 137L420 127','#17212d',3)+path('M404 228L424 228 M414 218V238',a,4)
def github(a):
    return rect(52,130,110,95,stroke=a)+rect(223,130,110,95,stroke=a)+rect(394,130,110,95,stroke=a)+rect(540,153,49,49,stroke=a)+path('M162 178H223 M333 178H394 M504 178H540',a,4)+path('M82 160H130 M82 178H116 M251 160H302 M251 178H284 M423 160H474 M423 178H455',a)+path('M300 129C325 83 406 82 432 128',a,2,'6 7')
def training(a):
    return rect(71,73,342,216,stroke=a)+path('M110 105H372 M110 252H372',a,2)+rect(110,126,118,92,'#313022',a)+bars(247,131,[118,89,108],a)+rect(464,105,109,66,stroke=a)+rect(464,207,109,66,stroke=a)+path('M413 180H440V138H464 M440 180V240H464',a)+circle(174,172,18,a)
def harness(a):
    return rect(77,59,486,246,stroke=a)+rect(102,88,117,185,stroke=a)+rect(258,88,117,185,stroke=a)+rect(414,88,117,185,stroke=a)+path('M219 180H258 M375 180H414',a,4)+''.join(circle(x,119,9,a) for x in (161,316,472))+bars(125,155,[68,48,62],a)+bars(281,155,[68,48,62],a)+bars(437,155,[68,48,62],a)+path('M158 273V291H477V273',a,2)
def migration(a):
    return rect(65,75,208,210,stroke=a)+rect(375,75,208,210,stroke=a)+path('M273 180H375 M347 165L375 180L347 195',a,4)+bars(91,109,[126,91,116,78,101],a)+path('M111 230H231',a,2)+rect(401,111,67,61,'#193b49',a)+rect(485,111,67,61,'#193b49',a)+rect(401,190,151,53,'#193b49',a)
def stack(a):
    return path('M320 60L508 123L320 186L132 123Z',a,4)+path('M132 174L320 237L508 174 M132 225L320 288L508 225',a,4)+circle(320,125,23,a)+circle(234,197,8,a)+circle(406,197,8,a)+circle(320,268,8,a)
def isolation(a):
    return rect(67,82,209,196,stroke=a)+rect(366,82,209,196,stroke=a)+path('M276 180H366',a,3,'7 7')+path('M320 76V284',a,5)+circle(170,178,38,a)+circle(170,178,23,'#202a37')+bars(397,121,[131,100,115],a)+path('M425 232L450 250L497 204',a,5)
def setup(a):
    return rect(61,62,518,239,stroke=a)+path('M61 99H579 M246 99V301',a,2)+circle(88,81,5,a)+circle(106,81,5,'#61748b')+circle(124,81,5,'#61748b')+bars(89,131,[122,88,109,73,97],a)+rect(275,128,81,81,stroke=a)+rect(375,128,81,81,stroke=a)+rect(475,128,72,81,stroke=a)+path('M315 209V251H511V209',a,3)
def typescript(a):
    return rect(89,77,204,205,stroke=a)+rect(347,77,204,205,stroke=a)+path('M293 180H347',a,4)+path('M118 110H261 M118 139H230 M118 168H247 M118 197H208 M118 226H245',a,4)+path('M377 113H520 M377 141H497 M377 169H510 M377 197H475 M377 225H511',a,4)+circle(320,180,8,a)

TOPICS = {
    'ai-clarity-framework-mvp-roadmap': ('#fbbf24', clarity),
    'ai-coding-agent-security-checklist': ('#a78bfa', security),
    'auditer-application-generee-ia-production': ('#a78bfa', audit),
    'autonomous-ai-coding-agents-github-workflow': ('#a78bfa', github),
    'former-equipe-claude-code-codex-2026': ('#fbbf24', training),
    'harness-engineering-agents-ia-fiables': ('#a78bfa', harness),
    'migrating-javascript-to-typescript-react-guide': ('#fbbf24', migration),
    'react-typescript-node-mvp-stack': ('#38bdf8', stack),
    'securiser-agents-code-opencode-isolation': ('#a78bfa', isolation),
    'setup-developpement-ia-omarchy-codex-claude-opencode': ('#a78bfa', setup),
    'typescript-6-react-node-changements': ('#38bdf8', typescript),
}

for slug,(accent,motif) in TOPICS.items():
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360"><defs><linearGradient id="g" x2="1" y2="1"><stop stop-color="#1b2230"/><stop offset="1" stop-color="#101419"/></linearGradient><pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="#fff" stroke-opacity=".04"/></pattern></defs><rect width="640" height="360" fill="url(#g)"/><rect width="640" height="360" fill="url(#grid)"/><circle cx="320" cy="180" r="190" fill="{accent}" opacity=".045"/>{motif(accent)}<path d="M48 319H592" stroke="{accent}" stroke-opacity=".35" stroke-width="2"/></svg>'''
    (OUT/f'{slug}.svg').write_text(svg,encoding='utf-8')
print(f'{len(TOPICS)} topic SVG sources generated')
