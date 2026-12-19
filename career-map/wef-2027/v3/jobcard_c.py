"""직업 지도 카드 3판c: 검정 바탕, 판정 한마디, 빨강~초록 띠 위 위치 점."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
_J = os.path.join(HERE, "wef_roles.json")
D = json.load(open(_J if os.path.exists(_J) else os.path.join(HERE, "..", "wef_roles.json")))
F = "file://" + os.path.join(HERE, "fonts")
INK = "#1B1B1B"; YEL = "#FFCC00"
RED, MID, GRN = (229, 72, 77), (245, 197, 24), (48, 164, 108)
LO, HI = -30, 44   # 158개 직업 값의 범위

TIERS = [  # (하한, 판정)
    (30, "모셔 가기 바쁜 직업"),
    (20, "부르는 곳 많은 직업"),
    (10, "쑥쑥 크는 직업"),
    (3, "꾸준히 느는 직업"),
    (-2, "제자리걸음 직업"),
    (-14, "살짝 주춤한 직업"),
    (-999, "변신이 필요한 직업"),
]

def verdict(v):
    for lo, t in TIERS:
        if v >= lo:
            return t

def color(v):
    def mix(a, b, t): return tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))
    c = mix(RED, MID, (v - LO) / (0 - LO)) if v < 0 else mix(MID, GRN, v / HI)
    return "rgb(%d,%d,%d)" % c

def line(r):
    v = r["net"]
    if v > 0:
        return f'일자리 {v}% 늘어날 전망 · 158개 중 증가율 {r["rank"]}위'
    if v < 0:
        return f'일자리 {-v}% 줄어들 전망 · 158개 중 감소율 {len(D) + 1 - r["rank"]}위'
    return '일자리 거의 그대로일 전망 · 158개 중 변화 없는 4개'

def card(r, source="WEF 미래 일자리 보고서 2027 · 2032년까지 내 직업은?"):
    W, H, P = 1200, 630, 64
    v = r["raw"]
    tx0, tx1, ty, th = P, W - P, 452, 22
    x = tx0 + (v - LO) / (HI - LO) * (tx1 - tx0)
    x = min(max(x, tx0 + 14), tx1 - 14)
    z = tx0 + (0 - LO) / (HI - LO) * (tx1 - tx0)
    zp = (z - tx0) / (tx1 - tx0) * 100
    c = color(v)
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Spoqa;src:url('{F}/SpoqaHanSansNeo-Regular.otf');font-weight:400}}
@font-face{{font-family:Spoqa;src:url('{F}/SpoqaHanSansNeo-Medium.otf');font-weight:500}}
@font-face{{font-family:Spoqa;src:url('{F}/SpoqaHanSansNeo-Bold.otf');font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}} body{{font-family:Spoqa;-webkit-font-smoothing:antialiased}}
#c{{position:relative;width:{W}px;height:{H}px;background:{INK};color:#fff;overflow:hidden}}
.a{{position:absolute}}
</style></head><body><div id="c">
<div class="a" style="left:{P}px;top:46px;font-size:26px;font-weight:500;color:#A8A8A8">{source}</div>
<div class="a" id="nm" style="left:{P}px;top:92px;width:{W-2*P}px;font-size:58px;font-weight:700;line-height:1.15;letter-spacing:-.02em;white-space:nowrap">{r["ko"]}</div>
<div class="a" id="vd" style="left:{P-4}px;top:170px;width:{W-2*P}px;font-size:116px;font-weight:700;line-height:1.1;letter-spacing:-.04em;white-space:nowrap;color:{c}">{verdict(r["net"])}</div>
<div class="a" style="left:{P}px;top:318px;font-size:32px;font-weight:500">{line(r)}</div>
<div class="a" style="left:{tx0}px;top:{ty}px;width:{tx1-tx0}px;height:{th}px;border-radius:{th}px;background:linear-gradient(90deg,rgb{RED} 0%,rgb{MID} {zp:.1f}%,rgb{GRN} 100%)"></div>
<div class="a" style="left:{x-23:.1f}px;top:{ty+th/2-23}px;width:46px;height:46px;border-radius:50%;background:#fff;border:8px solid {INK};box-shadow:0 0 0 3px #fff"></div>
<div class="a" style="left:{tx0}px;top:{ty+38}px;font-size:22px;font-weight:500;color:#A8A8A8">← 많이 줄어듦</div>
<div class="a" style="right:{P}px;top:{ty+38}px;font-size:22px;font-weight:500;color:#A8A8A8">많이 늘어남 →</div>
<div class="a" style="left:{P}px;top:{H-60}px;width:{W-2*P}px;height:1px;background:#444"></div>
<img class="a" src="{F}/wednesdata_logo_w_v2.1.png" style="left:{P}px;top:{H-47}px;height:34px">
<div class="a" style="right:{P}px;top:{H-46}px;font-size:26px;font-weight:700;color:{YEL}">158개 직업에서 내 직업 찾기 →</div>
</div><script>
for (const [id,s0] of [['nm',58],['vd',116]]) {{const e=document.getElementById(id);let s=s0;while(e.scrollWidth>e.clientWidth&&s>30){{s-=2;e.style.fontSize=s+'px'}}}}
</script></body></html>"""

if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "cards_c"), exist_ok=True)
    ranks = [int(a) for a in sys.argv[1:]] or [r["rank"] for r in D]
    for k in ranks:
        open(os.path.join(HERE, "cards_c", f"{k:03d}.html"), "w").write(card(D[k - 1]))
    print(" ".join(os.path.join(HERE, "cards_c", f"{k:03d}.html") for k in ranks))
