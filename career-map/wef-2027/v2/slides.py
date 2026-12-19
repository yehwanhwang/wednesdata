import json
import os
from hand import arrow

HERE = os.path.dirname(os.path.abspath(__file__))
_J = os.path.join(HERE, "wef_roles.json")
D = json.load(open(_J if os.path.exists(_J) else os.path.join(HERE, "..", "wef_roles.json")))
F = "file://" + os.path.join(HERE, "fonts")

CSS = f"""
@font-face{{font-family:Distort;src:url('{F}/Distort-Bold.ttf');font-weight:700}}
@font-face{{font-family:Pen;src:url('{F}/NanumPen.ttf')}}
@font-face{{font-family:Spoqa;src:url('{F}/SpoqaHanSansNeo-Regular.otf');font-weight:400}}
@font-face{{font-family:Spoqa;src:url('{F}/SpoqaHanSansNeo-Medium.otf');font-weight:500}}
@font-face{{font-family:Spoqa;src:url('{F}/SpoqaHanSansNeo-Bold.otf');font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:#1B1B1B;font-family:Spoqa;-webkit-font-smoothing:antialiased}}
.c{{position:relative;overflow:hidden}}
.abs{{position:absolute}}
svg{{position:absolute;left:0;top:0}}
"""


def pct(v):
    return ("+" if v > 0 else "") + f"{v}%"


def page(w, h, body, bg="#1B1B1B"):
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}
body{{background:{bg}}} .c{{width:{w}px;height:{h}px;background:{bg}}}</style></head>
<body><div class="c" id="c">{body}</div></body></html>"""


def footer(h):
    return f"""<div class="abs" style="left:64px;top:{h-86}px;font-size:20px;color:#8C8C8C;line-height:1.4">출처: 세계경제포럼(WEF), 미래 일자리 보고서 2027</div>
<img class="abs" src="{F}/wednesdata_logo_w_v2.1.png" style="right:64px;top:{h-98}px;width:145px">"""


# ---------- 1. cover: 158 bars ----------
def cover():
    W, H = 1080, 1440
    x0, x1 = 64, 1016
    n = len(D)
    pitch = (x1 - x0) / n
    bw = pitch - 2
    top, ppu = 490, 10.3  # px per %p
    base = top + 44 * ppu
    bars = []
    for i, r in enumerate(D):
        v = r["raw"]
        x = x0 + i * pitch
        hgt = abs(v) * ppu
        if hgt < 3:
            hgt = 3
        y = base - hgt if v >= 0 else base
        bars.append(f'<rect x="{x:.2f}" y="{y:.1f}" width="{bw:.2f}" height="{hgt:.1f}" fill="#636363"/>')
    grow = sum(1 for r in D if r["net"] > 0)
    svg = f'<svg width="{W}" height="{H}">' + "".join(bars)
    svg += f'<line x1="{x0}" x2="{x1}" y1="{base}" y2="{base}" stroke="#8C8C8C" stroke-width="2"/>'
    # extreme labels
    svg += f'<text x="{x0}" y="{top-22}" font-size="23" fill="#FFFFFF" font-family="Spoqa">보안 관리 전문가 <tspan font-weight="700" font-size="30">+44%</tspan></text>'
    low = base + 30 * ppu
    svg += f'<text x="{x1}" y="{low+44}" font-size="23" fill="#FFFFFF" text-anchor="end" font-family="Spoqa">우편 업무 종사자 <tspan font-weight="700" font-size="30">-30%</tspan></text>'
    svg += f'<text x="{x0}" y="{base+34}" font-size="20" fill="#8C8C8C" font-family="Spoqa">← 빨리 늘어날 직업</text>'
    svg += f'<text x="{x1}" y="{base-16}" font-size="20" fill="#8C8C8C" text-anchor="end" font-family="Spoqa">빨리 줄어들 직업 →</text>'
    # handwriting + arrow (outside the arrow's curl)
    svg += arrow([(372, 1060), (338, 1000), (306, 935), (296, 895)], seed=11, width=5)
    svg += "</svg>"
    body = svg + f"""
<div class="abs" style="left:64px;top:72px;font-family:Distort;font-weight:700;font-size:92px;line-height:1.12;color:#fff;letter-spacing:-1px">내 직업은<br>2032년까지<br>늘까, 줄까?</div>
<div class="abs" style="left:620px;top:96px;width:396px;font-size:21px;line-height:1.55;color:#A8A8A8">세계 고용주 1,500여 곳이 내다본<br>158개 직업의 5년 뒤 인원.<br>막대 하나가 직업 하나,<br>2027년 대비 2032년 증감률</div>
<div class="abs" style="left:392px;top:1050px;font-family:Pen;font-size:52px;line-height:1.05;color:#fff">158개 중 <span style="color:#FFCC00">128개</span>는<br>늘어나는 쪽</div>
""" + footer(H)
    return page(W, H, body)


# ---------- 2. developers ----------
DEV = ["Full stack engineers", "Data engineers", "Blockchain developers", "Devops engineer",
       "Software and applications developers", "Database administrators", "Software testers", "Web developers"]
DEV_KO = {"Devops engineer": "데브옵스 엔지니어"}


def devs():
    W, H = 1080, 1440
    rows = [next(r for r in D if r["en"] == e) for e in DEV]
    rows.sort(key=lambda r: -r["raw"])
    x0, x1 = 64, 1016
    lo, hi = -22, 32
    room = 118
    ppu = (x1 - x0 - 2 * room) / (hi - lo)
    zx = x0 + room + (-lo) * ppu
    y = 470
    rowh = 104
    out = []
    for r in rows:
        v = r["net"]
        hero = r["en"] == "Web developers"
        col = "#FFCC00" if hero else "#636363"
        tcol = "#FFCC00" if hero else "#FFFFFF"
        name = DEV_KO.get(r["en"], r["ko"])
        bh = 40
        by = y + 40
        L = abs(v) * ppu
        if v >= 0:
            out.append(f'<path d="M{zx},{by} h{L-6} a6,6 0 0 1 6,6 v{bh-12} a6,6 0 0 1 -6,6 h{-(L-6)} Z" fill="{col}"/>')
            out.append(f'<text x="{zx+10}" y="{y+26}" font-size="27" fill="{tcol}" font-family="Spoqa">{name}</text>')
            out.append(f'<text x="{zx+L+12}" y="{by+33}" font-size="36" font-weight="700" fill="{tcol}" font-family="Spoqa">{pct(v)}</text>')
        else:
            out.append(f'<path d="M{zx},{by} h{-(L-6)} a6,6 0 0 0 -6,6 v{bh-12} a6,6 0 0 0 6,6 h{L-6} Z" fill="{col}"/>')
            out.append(f'<text x="{zx-10}" y="{y+26}" font-size="27" fill="{tcol}" font-family="Spoqa" text-anchor="end">{name}</text>')
            out.append(f'<text x="{zx-L-12}" y="{by+33}" font-size="36" font-weight="700" fill="{tcol}" font-family="Spoqa" text-anchor="end">{pct(v).replace("−","-")}</text>')
        y += rowh
    svg = f'<svg width="{W}" height="{H}">' + f'<line x1="{zx}" x2="{zx}" y1="460" y2="{y+10}" stroke="#8C8C8C" stroke-width="2"/>' + "".join(out)
    # handwriting in the empty upper-left, arrow down to the web developer bar
    wy = 470 + rowh * 7 + 40
    svg += arrow([(128, 1000), (112, 1080), (122, 1160), (160, 1205), (214, wy - 14)], seed=5, width=5)
    svg += "</svg>"
    body = svg + f"""
<div class="abs" style="left:64px;top:72px;font-family:Distort;font-weight:700;font-size:92px;line-height:1.12;color:#fff;letter-spacing:-1px">같은 개발자,<br>다른 5년</div>
<div class="abs" style="left:64px;top:300px;font-size:21px;line-height:1.55;color:#A8A8A8">2027년 대비 2032년 인원 증감률 전망<br>세계 고용주 1,500여 곳 응답, 개발 직업 8개</div>
<div class="abs" style="left:80px;top:830px;font-family:Pen;font-size:52px;line-height:1.05;color:#fff">개발 직업 중<br><span style="color:#FFCC00">가장 빨리</span><br>줄어드는 자리</div>
""" + footer(H)
    return page(W, H, body)


# ---------- 3. body chart (white, 720) ----------
def body_top(n=15, hero="Nurses", label="2027년 대비 2032년 인원 증감률 전망"):
    W = 720
    rows = sorted(D, key=lambda r: -r["raw"])[:n]
    vmax = max(r["raw"] for r in rows)
    y = 8
    out = [f'<text x="0" y="{y+27}" font-size="27" fill="#7A7A7A" font-family="Spoqa">{label}</text>']
    y += 76
    for r in rows:
        h = r["en"] == hero
        out.append(f'<text x="0" y="{y+31}" font-size="31" fill="#1B1B1B" font-family="Spoqa">{r["ko"]}</text>')
        out.append(f'<text x="{W}" y="{y+33}" font-size="38" font-weight="700" fill="#1B1B1B" text-anchor="end" font-family="Spoqa">{pct(r["net"])}</text>')
        by = y + 48
        L = r["raw"] / vmax * W
        out.append(f'<rect x="0" y="{by}" width="{W}" height="16" rx="3" fill="#EFEFEF"/>')
        out.append(f'<rect x="0" y="{by}" width="{L:.1f}" height="16" rx="3" fill="{"#FFCC00" if h else "#ABABAB"}"/>')
        y += 96
    H = y
    svg = f'<svg width="{W}" height="{H}">' + "".join(out) + "</svg>"
    return page(W, H, svg, bg="#FFFFFF")


if __name__ == "__main__":
  os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
  for name, html in [("s1_cover", cover()), ("s2_devs", devs()), ("b1_top15", body_top())]:
    open(os.path.join(HERE, "out", name + ".html"), "w").write(html)
  print("ok")
