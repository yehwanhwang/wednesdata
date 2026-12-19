"""직업 지도 전용 미리보기 카드 (1200x630). 직업 하나에 한 장. 링크 미리보기(og:image)와 글 대표 이미지로 쓴다."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
_J = os.path.join(HERE, "wef_roles.json")
D = json.load(open(_J if os.path.exists(_J) else os.path.join(HERE, "..", "wef_roles.json")))
F = "file://" + os.path.join(HERE, "fonts")
INK = "#1B1B1B"; YEL = "#FFCC00"

def verdict(r):
    v = r["net"]
    if v > 0:
        return f'{v}<span class="pc">%</span><span class="vb">늘어날 전망</span>', f'158개 직업 중 증가율 {r["rank"]}위'
    if v < 0:
        return f'{-v}<span class="pc">%</span><span class="vb">줄어들 전망</span>', f'158개 직업 중 감소율 {len(D) + 1 - r["rank"]}위'
    return '<span class="vb" style="margin-left:0">제자리 전망</span>', '158개 직업 중 거의 그대로인 4개 가운데 하나'

def card(r, source="WEF 미래 일자리 보고서 2027 · 2032년까지 일자리 전망"):
    W, H, P = 1200, 630, 64
    FOOT = 104
    n = len(D)
    sx0, sx1 = P, W - P
    pitch = (sx1 - sx0) / n
    ppu = 1.25
    base = 474
    bars, me = [], None
    for i, d in enumerate(D):
        v = d["raw"]; h = max(abs(v) * ppu, 2)
        x = sx0 + i * pitch
        y = base - h if v >= 0 else base
        mine = d["rank"] == r["rank"]
        if mine: me = (x, y, h, v)
        bars.append(f'<rect x="{x:.2f}" y="{y:.1f}" width="{pitch-1.2:.2f}" height="{h:.1f}" fill="{INK}" opacity="{1 if mine else 0.2}"/>')
    mx, my, mh, mv = me
    cx = mx + (pitch - 1.2) / 2
    # pointer: a small triangle on the empty side of the bar
    if mv >= 0:
        ty = base + 8
        tri = f'<path d="M{cx:.1f},{ty} l-9,16 h18 z" fill="{INK}"/>'
    else:
        ty = base - 8
        tri = f'<path d="M{cx:.1f},{ty} l-9,-16 h18 z" fill="{INK}"/>'
    ends = (f'<text x="{sx0}" y="{base-64}" font-size="22" font-weight="500" fill="{INK}" font-family="Spoqa">← 많이 늘어나는 직업</text>'
            f'<text x="{sx1}" y="{base-64}" font-size="22" font-weight="500" fill="{INK}" text-anchor="end" font-family="Spoqa">많이 줄어드는 직업 →</text>')
    svg = f'<svg width="{W}" height="{H}" style="position:absolute;left:0;top:0">' + "".join(bars) + \
        f'<line x1="{sx0}" x2="{sx1}" y1="{base}" y2="{base}" stroke="{INK}" stroke-width="2"/>' + tri + ends + "</svg>"
    big, rank = verdict(r)
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Spoqa;src:url('{F}/SpoqaHanSansNeo-Regular.otf');font-weight:400}}
@font-face{{font-family:Spoqa;src:url('{F}/SpoqaHanSansNeo-Medium.otf');font-weight:500}}
@font-face{{font-family:Spoqa;src:url('{F}/SpoqaHanSansNeo-Bold.otf');font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}} body{{font-family:Spoqa;-webkit-font-smoothing:antialiased}}
#c{{position:relative;width:{W}px;height:{H}px;background:{YEL};color:{INK};overflow:hidden}}
.a{{position:absolute}}
.pc{{font-size:96px;letter-spacing:0;margin-left:2px}}
.vb{{font-size:84px;letter-spacing:-.03em;margin-left:22px}}
</style></head><body><div id="c">{svg}
<div class="a" style="left:{P}px;top:44px;font-size:28px;font-weight:500">{source}</div>
<div class="a" id="nm" style="left:{P}px;top:92px;width:{W-2*P}px;font-size:68px;font-weight:700;line-height:1.15;letter-spacing:-.02em;white-space:nowrap">{r["ko"]}</div>
<div class="a" style="left:{P-6}px;top:178px;font-size:150px;font-weight:700;line-height:1;letter-spacing:-.04em;white-space:nowrap">{big}</div>
<div class="a" style="left:{P}px;top:338px;font-size:34px;font-weight:700">{rank}</div>
<div class="a" style="left:0;top:{H-FOOT}px;width:{W}px;height:{FOOT}px;background:{INK}"></div>
<img class="a" src="{F}/wednesdata_logo_w_v2.1.png" style="left:{P}px;top:{H-FOOT+30}px;height:44px">
<div class="a" style="right:{P}px;top:{H-FOOT+30}px;font-size:34px;font-weight:700;color:{YEL}">내 직업 찾아보기 →</div>
</div><script>
const e=document.getElementById('nm');let s=68;while(e.scrollWidth>e.clientWidth&&s>36){{s-=2;e.style.fontSize=s+'px'}}
</script></body></html>"""

if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "cards"), exist_ok=True)
    ranks = [int(a) for a in sys.argv[1:]] or [r["rank"] for r in D]
    for k in ranks:
        r = D[k - 1]
        open(os.path.join(HERE, "cards", f"{k:03d}.html"), "w").write(card(r))
    print(" ".join(os.path.join(HERE, "cards", f"{k:03d}.html") for k in ranks))
