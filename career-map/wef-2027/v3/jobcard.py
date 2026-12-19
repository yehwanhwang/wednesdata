"""직업 지도 전용 미리보기 카드 (1200x630). 직업 하나에 한 장. 링크 미리보기(og:image)와 글 대표 이미지로 쓴다."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
_J = os.path.join(HERE, "wef_roles.json")
D = json.load(open(_J if os.path.exists(_J) else os.path.join(HERE, "..", "wef_roles.json")))
F = "file://" + os.path.join(HERE, "fonts")
INK = "#1B1B1B"; YEL = "#FFCC00"

def num(v):
    sign = "+" if v > 0 else "\u2212" if v < 0 else ""
    # the sign is set smaller and tighter than the digits so the number reads as one block
    s = f'<span style="font-size:176px;letter-spacing:-.06em;position:relative;top:-14px;margin-right:2px">{sign}</span>' if sign else ""
    return s + str(abs(v))

def card(r, source="WEF 미래 일자리 보고서 2027"):
    W, H, P = 1200, 630, 64
    FOOT = 92
    n = len(D)
    # strip: right column
    sx0, sx1 = 668, W - P
    pitch = (sx1 - sx0) / n
    ppu = 3.0
    base = 250 + 44 * ppu
    bars = []
    me = None
    for i, d in enumerate(D):
        v = d["raw"]; h = max(abs(v) * ppu, 2)
        x = sx0 + i * pitch
        y = base - h if v >= 0 else base
        mine = d["rank"] == r["rank"]
        if mine: me = (x, y, h, v)
        bars.append(f'<rect x="{x:.2f}" y="{y:.1f}" width="{pitch-0.9:.2f}" height="{h:.1f}" fill="{INK}" opacity="{1 if mine else 0.22}"/>')
    mx, my, mh, mv = me
    cx = mx + (pitch - 0.9) / 2
    # marker: dot + label on the opposite side of the bar
    up = mv < 0  # bar goes down -> label above baseline
    ly = base - 26 if up else base + 44
    anchor = "end" if cx > (sx0 + sx1) / 2 else "start"
    lx = cx + (-10 if anchor == "end" else 10)
    tick = f'<line x1="{cx:.1f}" x2="{cx:.1f}" y1="{base-18 if up else base+18}" y2="{base}" stroke="{INK}" stroke-width="3"/>'
    svg = f'<svg width="{W}" height="{H}" style="position:absolute;left:0;top:0">' + "".join(bars) + \
        f'<line x1="{sx0}" x2="{sx1}" y1="{base}" y2="{base}" stroke="{INK}" stroke-width="2"/>' + tick + \
        f'<text x="{lx:.1f}" y="{ly}" font-size="26" font-weight="700" fill="{INK}" text-anchor="{anchor}" font-family="Spoqa">158개 중 {r["rank"]}번째</text>' + \
        f'<text x="{sx0}" y="{250-14}" font-size="19" fill="{INK}" opacity="0.7" font-family="Spoqa">← 빨리 늘어나는 직업</text>' + \
        f'<text x="{sx1}" y="{base+30*ppu+30}" font-size="19" fill="{INK}" opacity="0.7" text-anchor="end" font-family="Spoqa">빨리 줄어드는 직업 →</text>' + "</svg>"
    name = r["ko"]
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Spoqa;src:url('{F}/SpoqaHanSansNeo-Regular.otf');font-weight:400}}
@font-face{{font-family:Spoqa;src:url('{F}/SpoqaHanSansNeo-Medium.otf');font-weight:500}}
@font-face{{font-family:Spoqa;src:url('{F}/SpoqaHanSansNeo-Bold.otf');font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}} body{{font-family:Spoqa;-webkit-font-smoothing:antialiased}}
#c{{position:relative;width:{W}px;height:{H}px;background:{YEL};color:{INK};overflow:hidden}}
.a{{position:absolute}}
</style></head><body><div id="c">{svg}
<div class="a" style="left:{P}px;top:54px;font-size:24px;font-weight:700;letter-spacing:.02em">직업 지도<span style="font-weight:400;opacity:.7;margin-left:14px">{source}</span></div>
<div class="a" id="nm" style="left:{P}px;top:118px;width:{W-2*P}px;font-size:60px;font-weight:700;line-height:1.15;letter-spacing:-.02em;white-space:nowrap">{name}</div>
<div class="a" style="left:{P-8}px;top:206px;font-size:232px;font-weight:700;line-height:1;letter-spacing:-.045em;white-space:nowrap">{num(r["net"])}<span style="font-size:120px;letter-spacing:0;margin-left:10px">%</span></div>
<div class="a" style="left:{P}px;top:452px;font-size:26px;font-weight:500">2027년 대비 2032년 인원 전망</div>
<div class="a" style="left:0;top:{H-FOOT}px;width:{W}px;height:{FOOT}px;background:{INK}"></div>
<img class="a" src="{F}/wednesdata_logo_w_v2.1.png" style="left:{P}px;top:{H-FOOT+26}px;height:40px">
<div class="a" style="right:{P}px;top:{H-FOOT+28}px;font-size:26px;font-weight:700;color:#fff">내 직업은 늘까, 줄까?<span style="color:{YEL};margin-left:14px">158개 직업에서 찾아보기 →</span></div>
</div><script>
const e=document.getElementById('nm');let s=60;while(e.scrollWidth>e.clientWidth&&s>36){{s-=2;e.style.fontSize=s+'px'}}
</script></body></html>"""

if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "cards"), exist_ok=True)
    ranks = [int(a) for a in sys.argv[1:]] or [r["rank"] for r in D]
    for k in ranks:
        r = D[k - 1]
        open(os.path.join(HERE, "cards", f"{k:03d}.html"), "w").write(card(r))
    print(" ".join(os.path.join(HERE, "cards", f"{k:03d}.html") for k in ranks))
