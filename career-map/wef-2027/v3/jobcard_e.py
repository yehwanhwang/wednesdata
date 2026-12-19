"""직업 지도 카드 8안: 2032 직업 시세(주식 시세판 모양)."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from families import FAMILIES
_J = os.path.join(HERE, "wef_roles.json")
D = json.load(open(_J if os.path.exists(_J) else os.path.join(HERE, "..", "wef_roles.json")))
F = "file://" + os.path.join(HERE, "fonts")
INK = "#1B1B1B"; YEL = "#FFCC00"; UP = "#2BB673"; DN = "#F0484E"; GR = "#9A9A9A"

def col(v): return UP if v > 0 else DN if v < 0 else GR
def mv(v, pct=True):
    a = "▲" if v > 0 else "▼" if v < 0 else ""
    return f'{a}{abs(v)}%'

def family(k):
    for name, rs in FAMILIES:
        if k in rs: return name, rs

def card(r):
    W, H, P = 1200, 630, 56
    k, v = r["rank"], r["net"]
    fname, rs = family(k)
    peers = sorted([q for q in rs if q != k], key=lambda q: abs(q - k))[:3]
    peers.sort()
    c = col(v)
    # chart: 2027=100 -> 2032=100+net, fixed y-range for all cards
    cx0, cx1, cy0, cy1 = 700, 1120, 150, 400
    ymin, ymax = 60, 150
    Y = lambda val: cy1 - (val - ymin) / (ymax - ymin) * (cy1 - cy0)
    y0, y1 = Y(100), Y(100 + v)
    svg = f'''<svg width="{W}" height="{H}" style="position:absolute;left:0;top:0">
<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c}" stop-opacity=".35"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></linearGradient></defs>
<line x1="{cx0}" x2="{cx1}" y1="{y0:.1f}" y2="{y0:.1f}" stroke="#555" stroke-width="2" stroke-dasharray="6 8"/>
<path d="M{cx0},{y0:.1f} L{cx1},{y1:.1f} L{cx1},{cy1+10} L{cx0},{cy1+10} Z" fill="url(#g)"/>
<line x1="{cx0}" x2="{cx1}" y1="{y0:.1f}" y2="{y1:.1f}" stroke="{c}" stroke-width="6" stroke-linecap="round"/>
<circle cx="{cx0}" cy="{y0:.1f}" r="9" fill="#fff"/>
<circle cx="{cx1}" cy="{y1:.1f}" r="13" fill="{c}" stroke="{INK}" stroke-width="4"/>
<text x="{cx0}" y="{y0-22:.1f}" fill="#BDBDBD" font-size="26" font-weight="500" font-family="Spoqa" text-anchor="middle">100명</text>
<text x="{cx1 if v >= 0 else cx1-26}" y="{y1-26 if v >= 0 else y1+42:.1f}" fill="{c}" font-size="34" font-weight="700" font-family="Spoqa" text-anchor="{'middle' if v >= 0 else 'end'}">{100+v}명</text>
<text x="{cx0}" y="{cy1+58}" fill="#BDBDBD" font-size="28" font-weight="500" font-family="Spoqa" text-anchor="middle">2027</text>
<text x="{cx1}" y="{cy1+60}" fill="#fff" font-size="36" font-weight="700" font-family="Spoqa" text-anchor="middle">2032</text>
</svg>'''
    pe = "".join(f'<div class="pe"><span class="pn">{D[q-1]["ko"]}</span><span style="color:{col(D[q-1]["net"])}">{mv(D[q-1]["net"])}</span></div>' for q in peers)
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Spoqa;src:url('{F}/SpoqaHanSansNeo-Regular.otf');font-weight:400}}
@font-face{{font-family:Spoqa;src:url('{F}/SpoqaHanSansNeo-Medium.otf');font-weight:500}}
@font-face{{font-family:Spoqa;src:url('{F}/SpoqaHanSansNeo-Bold.otf');font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}} body{{font-family:Spoqa;-webkit-font-smoothing:antialiased}}
#c{{position:relative;width:{W}px;height:{H}px;background:{INK};color:#fff;overflow:hidden}}
.a{{position:absolute}}
.pes{{position:absolute;left:{P}px;top:478px;width:{W-2*P}px;display:flex;gap:14px;align-items:center}}
.pes .lb{{font-size:22px;color:{GR};font-weight:500;margin-right:6px;white-space:nowrap}}
.pe{{flex:1;min-width:0;background:#2A2A2A;border-radius:10px;padding:12px 16px;display:flex;justify-content:space-between;gap:10px;font-size:24px;font-weight:700;white-space:nowrap}}
.pn{{overflow:hidden;text-overflow:ellipsis;color:#DADADA;font-weight:500}}
</style></head><body><div id="c">{svg}
<div class="a" style="left:{P}px;top:40px;font-size:60px;font-weight:700;letter-spacing:-.03em;line-height:1"><span style="color:{YEL}">2032</span> 직업 시세</div>
<div class="a" style="right:{P}px;top:62px;font-size:22px;font-weight:500;color:{GR}">WEF 미래 일자리 보고서 2027</div>
<div class="a" id="nm" style="left:{P}px;top:150px;width:600px;font-size:52px;font-weight:700;letter-spacing:-.02em;white-space:nowrap">{r["ko"]}</div>
<div class="a" style="left:{P}px;top:218px;font-size:24px;font-weight:500;color:{GR}">{fname} 업종 · 158개 중 {k}위</div>
<div class="a" style="left:{P-6}px;top:262px;font-size:132px;font-weight:700;letter-spacing:-.04em;line-height:1;color:{c}">{mv(v)}</div>
<div class="a" style="left:{P}px;top:410px;font-size:24px;font-weight:500;color:#BDBDBD">2027년 대비 2032년 일자리 전망</div>
<div class="pes"><span class="lb">같은 업종</span>{pe}</div>
<div class="a" style="left:0;top:{H-64}px;width:{W}px;height:1px;background:#333"></div>
<img class="a" src="{F}/wednesdata_logo_w_v2.1.png" style="left:{P}px;top:{H-48}px;height:32px">
<div class="a" style="right:{P}px;top:{H-50}px;font-size:26px;font-weight:700;color:{YEL}">내 직업 시세 보기 →</div>
</div><script>
const e=document.getElementById('nm');let s=52;while(e.scrollWidth>e.clientWidth&&s>28){{s-=2;e.style.fontSize=s+'px'}}
</script></body></html>"""

if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "cards_e"), exist_ok=True)
    ranks = [int(a) for a in sys.argv[1:]] or [r["rank"] for r in D]
    for k in ranks:
        open(os.path.join(HERE, "cards_e", f"{k:03d}.html"), "w").write(card(D[k - 1]))
    print(" ".join(os.path.join(HERE, "cards_e", f"{k:03d}.html") for k in ranks))
