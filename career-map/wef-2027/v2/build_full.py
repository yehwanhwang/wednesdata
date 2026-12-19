"""All images for the WEF 2027 career-map post (Ghost body charts, feature image, SNS carousel)."""
import os
from slides import D, F, page, footer, pct, cover, devs, body_top, HERE
from hand import arrow

OUT = os.path.join(HERE, "out")
BY = {r["en"]: r for r in D}


def rounded_bar(x, y, L, h, col, r=6, left=False):
    if L < r * 2:
        return f'<rect x="{x - L if left else x}" y="{y}" width="{L}" height="{h}" fill="{col}"/>'
    if not left:
        return f'<path d="M{x},{y} h{L-r} a{r},{r} 0 0 1 {r},{r} v{h-2*r} a{r},{r} 0 0 1 -{r},{r} h{-(L-r)} Z" fill="{col}"/>'
    return f'<path d="M{x},{y} h{-(L-r)} a{r},{r} 0 0 0 -{r},{r} v{h-2*r} a{r},{r} 0 0 0 {r},{r} h{L-r} Z" fill="{col}"/>'


# ---------- dark ranked list (lead-chart format) ----------
def dark_rank(rows, hero, title, desc, note, note_xy, arrow_pts, seed):
    W, H = 1080, 1440
    x0, x1 = 64, 1016
    namew = 452
    bx = x0 + namew
    vmax = max(abs(r["raw"]) for r in rows)
    bl = x1 - bx - 120
    y = 420
    pitch = 58
    out = []
    for r in rows:
        h = r["en"] == hero
        col = "#FFCC00" if h else "#636363"
        tcol = "#FFCC00" if h else "#FFFFFF"
        L = abs(r["raw"]) / vmax * bl
        out.append(f'<text x="{x0}" y="{y+31}" font-size="31" fill="{tcol}" font-family="Spoqa">{r["ko"]}</text>')
        out.append(rounded_bar(bx, y + 4, L, 36, col))
        out.append(f'<text x="{bx+L+14}" y="{y+35}" font-size="34" font-weight="700" fill="{tcol}" font-family="Spoqa">{pct(r["net"])}</text>')
        y += pitch
    svg = f'<svg width="{W}" height="{H}">' + "".join(out) + (arrow(arrow_pts, seed=seed, width=5) if note else "") + "</svg>"
    body = svg + f"""
<div class="abs" style="left:64px;top:72px;font-family:Distort;font-weight:700;font-size:92px;line-height:1.12;color:#fff;letter-spacing:-1px">{title}</div>
<div class="abs" style="left:64px;top:300px;font-size:21px;line-height:1.55;color:#A8A8A8">{desc}</div>
""" + (f'<div class="abs" style="left:{note_xy[0]}px;top:{note_xy[1]}px;font-family:Pen;font-size:52px;line-height:1.05;color:#fff">{note}</div>' if note else "") + footer(H)
    return page(W, H, body)


def s_top15():
    rows = sorted(D, key=lambda r: -r["raw"])[:15]
    # nurses is row 8 (index 7): y = 420 + 7*58 = 826
    return dark_rank(rows, "Nurses", "빨리 늘어날<br>직업 15",
                     "2027년 대비 2032년 인원 증감률 전망<br>세계 고용주 1,500여 곳 응답, 158개 직업 중 위 15개",
                     None, None,
                     [(700, 1000), (640, 935), (560, 880), (470, 856)], 21)


def s_bot15():
    rows = sorted(D, key=lambda r: r["raw"])[:15]
    # web developers is row 4 (index 3): y = 420 + 3*58 = 594
    return dark_rank(rows, "Web developers", "빨리 줄어들<br>직업 15",
                     "2027년 대비 2032년 인원 증감률 전망<br>세계 고용주 1,500여 곳 응답, 158개 직업 중 아래 15개",
                     None, None,
                     [(760, 850), (790, 760), (760, 680), (700, 625)], 33)


def s_cta():
    from families import FAMILIES
    W, H = 1080, 1440
    items = []
    for i, (name, rs) in enumerate(FAMILIES):
        col, row = i % 2, i // 2
        x = 64 + col * 476
        y = 470 + row * 74
        items.append(f'<div class="abs" style="left:{x}px;top:{y}px;width:452px;height:58px;border-top:2px solid #3A3A3A;padding-top:14px;font-size:30px;color:#fff">{name}<span style="color:#8C8C8C;font-size:26px;margin-left:12px">{len(rs)}</span></div>')
    body = "".join(items) + f"""
<div class="abs" style="left:64px;top:72px;font-family:Distort;font-weight:700;font-size:92px;line-height:1.12;color:#fff;letter-spacing:-1px">내 직업은<br>어디쯤일까?</div>
<div class="abs" style="left:64px;top:300px;font-size:21px;line-height:1.55;color:#A8A8A8">158개 직업 전체를 직업군 14개로 묶어<br>증감률과 순위를 정리했습니다</div>
<div class="abs" style="left:64px;top:1030px;font-family:Pen;font-size:58px;line-height:1.1;color:#fff">웬즈데이터 <span style="color:#FFCC00">직업 지도</span>에서<br>찾아보세요</div>
<div class="abs" style="left:64px;top:1190px;font-size:34px;font-weight:700;color:#fff">wednesdata.com</div>
""" + footer(H)
    return page(W, H, body)


# ---------- feature / og image (16:9) ----------
def feature():
    W, H = 1200, 675
    x0, x1 = 600, 1136
    n = len(D)
    pitch = (x1 - x0) / n
    bw = max(pitch - 1.2, 1.4)
    top, ppu = 120, 5.6
    base = top + 44 * ppu
    bars = []
    for i, r in enumerate(D):
        v = r["raw"]
        hgt = max(abs(v) * ppu, 2)
        x = x0 + i * pitch
        y = base - hgt if v >= 0 else base
        bars.append(f'<rect x="{x:.2f}" y="{y:.1f}" width="{bw:.2f}" height="{hgt:.1f}" fill="#636363"/>')
    svg = f'<svg width="{W}" height="{H}">' + "".join(bars)
    svg += f'<line x1="{x0}" x2="{x1}" y1="{base}" y2="{base}" stroke="#8C8C8C" stroke-width="1.5"/>'
    svg += f'<text x="{x0}" y="{top-14}" font-size="17" fill="#fff" font-family="Spoqa">보안 관리 전문가 <tspan font-weight="700" font-size="21">+44%</tspan></text>'
    svg += f'<text x="{x1}" y="{base+30*ppu+30}" font-size="17" fill="#fff" text-anchor="end" font-family="Spoqa">우편 업무 종사자 <tspan font-weight="700" font-size="21">-30%</tspan></text>'
    svg += arrow([(742, 470), (728, 440), (716, 405), (712, 380)], seed=4, width=3.6, head=20)
    svg += "</svg>"
    body = svg + f"""
<div class="abs" style="left:56px;top:64px;font-family:Distort;font-weight:700;font-size:70px;line-height:1.14;color:#fff;letter-spacing:-1px">128개는 늘고<br>26개는 준다</div>
<div class="abs" style="left:56px;top:250px;width:470px;font-size:19px;line-height:1.6;color:#A8A8A8">세계 고용주 1,500여 곳이 내다본<br>158개 직업의 2027년 대비 2032년 인원.<br>막대 하나가 직업 하나</div>
<div class="abs" style="left:640px;top:478px;font-family:Pen;font-size:40px;line-height:1.05;color:#fff">내 직업은<br><span style="color:#FFCC00">어디쯤</span>일까</div>
<div class="abs" style="left:56px;top:{H-58}px;font-size:16px;color:#8C8C8C">출처: 세계경제포럼(WEF), 미래 일자리 보고서 2027</div>
<img class="abs" src="{F}/wednesdata_logo_w_v2.1.png" style="right:64px;top:{H-66}px;width:128px">
"""
    return page(W, H, body)


# ---------- white body charts (720 wide) ----------
def body_rank(rows, hero, vmax):
    """Compact list: name | bar | value on one row (720 canvas, 3x)."""
    W = 720
    namew = 372
    vw = 112
    bl = W - namew - vw
    y = 8
    out = [f'<text x="0" y="{y+27}" font-size="27" fill="#7A7A7A" font-family="Spoqa">2027년 대비 2032년 인원 증감률 전망</text>']
    y += 66
    for r in rows:
        h = r["en"] == hero
        out.append(f'<text x="0" y="{y+30}" font-size="29" fill="#1B1B1B" font-family="Spoqa">{r["ko"]}</text>')
        L = abs(r["raw"]) / vmax * bl
        out.append(f'<rect x="{namew}" y="{y+8}" width="{bl}" height="22" rx="3" fill="#EFEFEF"/>')
        out.append(f'<rect x="{namew}" y="{y+8}" width="{L:.1f}" height="22" rx="3" fill="{"#FFCC00" if h else "#ABABAB"}"/>')
        out.append(f'<text x="{W}" y="{y+32}" font-size="34" font-weight="700" fill="#1B1B1B" text-anchor="end" font-family="Spoqa">{pct(r["net"])}</text>')
        y += 54
    svg = f'<svg width="{W}" height="{y}">' + "".join(out) + "</svg>"
    return page(W, y, svg, bg="#FFFFFF")


def body_top15():
    return body_rank(sorted(D, key=lambda r: -r["raw"])[:15], "Nurses", 44.1)


def body_bottom():
    return body_rank(sorted(D, key=lambda r: r["raw"])[:15], "Web developers", 30)


DEV = ["Full stack engineers", "Data engineers", "Blockchain developers", "Devops engineer",
       "Software and applications developers", "Database administrators", "Software testers", "Web developers"]
DEV_KO = {"Devops engineer": "데브옵스 엔지니어"}


def body_devs():
    W = 720
    rows = sorted((BY[e] for e in DEV), key=lambda r: -r["raw"])
    lo, hi = -22, 32
    rl, rr = 100, 124
    ppu = (W - rl - rr) / (hi - lo)
    zx = rl + (-lo) * ppu
    y = 8
    out = [f'<text x="0" y="{y+27}" font-size="27" fill="#7A7A7A" font-family="Spoqa">개발 직업 8개, 2032년까지 인원 증감률</text>']
    y += 70
    top = y
    for r in rows:
        v = r["net"]
        h = r["en"] == "Web developers"
        col = "#FFCC00" if h else "#ABABAB"
        name = DEV_KO.get(r["en"], r["ko"])
        L = abs(r["raw"]) * ppu
        by = y + 42
        if v >= 0:
            out.append(f'<text x="{zx+10}" y="{y+30}" font-size="27" fill="#1B1B1B" font-family="Spoqa">{name}</text>')
            out.append(rounded_bar(zx, by, L, 30, col, r=4))
            out.append(f'<text x="{zx+L+10}" y="{by+28}" font-size="34" font-weight="700" fill="#1B1B1B" font-family="Spoqa">{pct(v)}</text>')
        else:
            out.append(f'<text x="{zx-10}" y="{y+30}" font-size="27" fill="#1B1B1B" text-anchor="end" font-family="Spoqa">{name}</text>')
            out.append(rounded_bar(zx, by, L, 30, col, r=4, left=True))
            out.append(f'<text x="{zx-L-10}" y="{by+28}" font-size="34" font-weight="700" fill="#1B1B1B" text-anchor="end" font-family="Spoqa">{pct(v)}</text>')
        y += 92
    out.insert(1, f'<line x1="{zx}" x2="{zx}" y1="{top-6}" y2="{y-10}" stroke="#7A7A7A" stroke-width="2"/>')
    svg = f'<svg width="{W}" height="{y}">' + "".join(out) + "</svg>"
    return page(W, y, svg, bg="#FFFFFF")


if __name__ == "__main__":
    jobs = {
        "c1_cover": cover(), "c2_top15": s_top15(), "c3_bottom15": s_bot15(), "c4_devs": devs(), "c5_cta": s_cta(),
        "fi_feature": feature(),
        "b1_top15": body_top15(), "b2_bottom15": body_bottom(), "b3_devs": body_devs(),
    }
    for k, v in jobs.items():
        open(os.path.join(OUT, k + ".html"), "w").write(v)
    print(" ".join(os.path.join(OUT, k + ".html") for k in jobs))
