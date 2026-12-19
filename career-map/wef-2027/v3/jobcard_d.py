"""직업 지도 카드 7안: 2032 직업 차트(음원 차트 모양). 내 직업 줄을 위아래 이웃과 함께 보여 준다."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
_J = os.path.join(HERE, "wef_roles.json")
D = json.load(open(_J if os.path.exists(_J) else os.path.join(HERE, "..", "wef_roles.json")))
F = "file://" + os.path.join(HERE, "fonts")
INK = "#1B1B1B"; YEL = "#FFCC00"; UP = "#14905A"; DN = "#E0393E"; GR = "#9A9A9A"

def move(v):
    if v > 0: return f'<span style="color:{UP}">▲</span>{v}%'
    if v < 0: return f'<span style="color:{DN}">▼</span>{-v}%'
    return f'<span style="color:{GR}">–</span>0%'

def card(r):
    W, H, P = 1200, 630, 56
    n = len(D); k = r["rank"]
    lo = min(max(k - 1, 1), n - 2)
    rows = []
    for q in range(lo, lo + 3):
        d = D[q - 1]; me = q == k
        bg = YEL if me else "transparent"
        col = INK if me else "#A3A3A3"
        rows.append(f'''<div class="row" style="background:{bg};color:{col}">
<div class="rk">{q}{"<small>/" + str(n) + "</small>" if me else ""}</div><div class="mv" style="color:{col}">{move(d["net"])}</div>
<div class="nm{' me' if me else ''}">{d["ko"]}</div></div>''')
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Spoqa;src:url('{F}/SpoqaHanSansNeo-Regular.otf');font-weight:400}}
@font-face{{font-family:Spoqa;src:url('{F}/SpoqaHanSansNeo-Medium.otf');font-weight:500}}
@font-face{{font-family:Spoqa;src:url('{F}/SpoqaHanSansNeo-Bold.otf');font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}} body{{font-family:Spoqa;-webkit-font-smoothing:antialiased}}
#c{{position:relative;width:{W}px;height:{H}px;background:#fff;color:{INK};overflow:hidden}}
.hd{{height:190px;background:{INK};color:#fff;padding:50px {P}px 0}}
.t{{font-size:84px;font-weight:700;letter-spacing:-.03em;line-height:1}}
.t b{{color:{YEL}}}
.s{{font-size:24px;font-weight:500;color:#BDBDBD;margin-top:18px}}
.list{{padding:12px 0 0}}
.row{{display:flex;align-items:center;height:112px;padding:0 {P}px}}
.rk{{width:236px;white-space:nowrap;font-size:68px;font-weight:700;letter-spacing:-.03em}}
.mv{{width:150px;font-size:34px;font-weight:700}}
.rk small{{font-size:38px;font-weight:700;margin-left:6px;letter-spacing:0}}
.nm{{flex:1;font-size:46px;font-weight:700;white-space:nowrap;overflow:hidden;letter-spacing:-.02em}}
.ft{{position:absolute;left:0;bottom:0;width:{W}px;height:92px;background:{INK};display:flex;align-items:center;justify-content:space-between;padding:0 {P}px}}
.ft span{{font-size:28px;font-weight:700;color:{YEL}}}
</style></head><body><div id="c">
<div class="hd"><div class="t"><b>2032</b> 직업 전망 차트</div>
<div class="s">WEF 미래 일자리 보고서 2027 · 2032년까지 일자리가 많이 늘어나는 순서 · 전체 158개 직업</div></div>
<div class="list">{''.join(rows)}</div>
<div class="ft"><img src="{F}/wednesdata_logo_w_v2.1.png" style="height:58px"><span>158개 직업에서 내 직업 찾기 →</span></div>
</div><script>
document.querySelectorAll('.nm').forEach(e=>{{let s=46;while(e.scrollWidth>e.clientWidth&&s>26){{s-=2;e.style.fontSize=s+'px'}}}})
</script></body></html>"""

if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "cards_d"), exist_ok=True)
    ranks = [int(a) for a in sys.argv[1:]] or [r["rank"] for r in D]
    for k in ranks:
        open(os.path.join(HERE, "cards_d", f"{k:03d}.html"), "w").write(card(D[k - 1]))
    print(" ".join(os.path.join(HERE, "cards_d", f"{k:03d}.html") for k in ranks))
