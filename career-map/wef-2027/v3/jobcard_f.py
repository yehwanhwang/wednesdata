"""직업 지도 카드 안 1: 2032 커리어 환승 안내. 내 직업의 증감과, O*NET '비슷한 직업' 가운데 가까운 직업 셋."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(os.path.join(HERE, "onet", "transit.json")))
F = "file://" + os.path.join(HERE, "fonts")
INK = "#1B1B1B"; YEL = "#FFCC00"; UP = "#14905A"; DN = "#E0393E"; GR = "#8A8A8A"
TIER = {"very close": "아주 가까운 직업", "close": "가까운 직업", "distant": "먼 직업"}

def pct(v, big=False):
    if v > 0: return f'<span class="ar" style="color:{UP}">▲</span>{v}%'
    if v < 0: return f'<span class="ar" style="color:{DN}">▼</span>{-v}%'
    return f'<span class="ar" style="color:{GR}">–</span>0%'

def card(p):
    W, H, P = 1200, 630, 56
    if p["picks"]:
        rows = p["picks"]
        if p["net"] <= 0: title = "가까운 환승역"
        elif all(r["net"] > p["net"] for r in rows): title = "더 빨리 느는 가까운 직업"
        else: title = "함께 느는 가까운 직업"
        note = ""
    else:
        rows = p["nearest"]; title = "가장 비슷한 직업"
        note = ""
    items = "".join(f'''<div class="st"><i></i><div class="nm">{r["ko"]}</div><div class="v">{pct(r["net"])}</div>
<div class="tg">{TIER[r["tier"]]}</div></div>''' for r in rows)
    me_lbl = "줄어드는 직업" if p["net"] < 0 else "늘어나는 직업" if p["net"] > 0 else "제자리 직업"
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Spoqa;src:url('{F}/SpoqaHanSansNeo-Regular.otf');font-weight:400}}
@font-face{{font-family:Spoqa;src:url('{F}/SpoqaHanSansNeo-Medium.otf');font-weight:500}}
@font-face{{font-family:Spoqa;src:url('{F}/SpoqaHanSansNeo-Bold.otf');font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}} body{{font-family:Spoqa;-webkit-font-smoothing:antialiased}}
#c{{position:relative;width:{W}px;height:{H}px;background:#fff;color:{INK};overflow:hidden}}
.hd{{height:178px;background:{INK};color:#fff;padding:46px {P}px 0}}
.t{{font-size:80px;font-weight:700;letter-spacing:-.03em;line-height:1}} .t b{{color:{YEL}}}
.s{{font-size:23px;font-weight:500;color:#BDBDBD;margin-top:16px}}
.bd{{display:flex;height:360px}}
.me{{width:430px;background:{YEL};padding:34px 40px 0 {P}px}}
.me .k{{font-size:24px;font-weight:700;opacity:.7}}
.me .n{{word-break:keep-all;font-size:48px;font-weight:700;letter-spacing:-.03em;line-height:1.12;margin-top:10px}}
.me .p{{font-size:88px;font-weight:700;letter-spacing:-.04em;line-height:1;margin-top:18px}}
.me .p .ar{{font-size:60px;margin-right:4px}}
.me .q{{font-size:22px;font-weight:500;margin-top:10px;opacity:.75}}
.to{{flex:1;padding:26px {P}px 0 44px;position:relative}}
.to h3{{font-size:25px;font-weight:700;color:{GR};margin-bottom:10px}}
.line{{position:absolute;left:58px;top:92px;width:8px;height:{max(len(rows)-1,0)*86}px;background:{INK};border-radius:4px}}
.st{{position:relative;display:grid;grid-template-columns:1fr auto;align-items:baseline;height:86px;padding-left:46px}}
.st i{{position:absolute;left:0;top:14px;width:30px;height:30px;border-radius:50%;background:#fff;border:7px solid {INK}}}
.nm{{font-size:38px;font-weight:700;letter-spacing:-.03em;white-space:nowrap;overflow:hidden}}
.v{{font-size:40px;font-weight:700;letter-spacing:-.02em;padding-left:16px}}
.tg{{font-size:20px;font-weight:500;color:{GR};margin-top:-2px}}
.note{{font-size:22px;font-weight:700;color:{INK};padding-left:46px;margin-top:2px}}
.ft{{position:absolute;left:0;bottom:0;width:{W}px;height:92px;background:{INK};display:flex;align-items:center;justify-content:space-between;padding:0 {P}px}}
.ft span{{font-size:28px;font-weight:700;color:{YEL}}}
</style></head><body><div id="c">
<div class="hd"><div class="t"><b>2032</b> 커리어 환승 안내</div>
<div class="s">WEF 미래 일자리 보고서 2027 · 2032년까지 일자리 증감 · 비슷한 직업은 O*NET 기준</div></div>
<div class="bd"><div class="me"><div class="k">지금 내 직업</div><div class="n">{p["ko"]}</div>
<div class="p">{pct(p["net"])}</div><div class="q">{me_lbl} · 2032년까지 일자리</div></div>
<div class="to"><h3>{title}</h3><div class="line"></div>{items}{note}</div></div>
<div class="ft"><img src="{F}/wednesdata_logo_w_v2.1.png" style="height:58px"><span>158개 직업의 환승역 찾기 →</span></div>
</div><script>
document.querySelectorAll('.nm').forEach(e=>{{let s=38;while(e.scrollWidth>e.clientWidth&&s>22){{s-=2;e.style.fontSize=s+'px'}}}})
document.querySelectorAll('.me .n').forEach(e=>{{let s=48;while(e.scrollHeight>120&&s>30){{s-=2;e.style.fontSize=s+'px'}}}})
</script></body></html>"""

if __name__ == "__main__":
    out = os.path.join(HERE, "cards_f"); os.makedirs(out, exist_ok=True)
    names = sys.argv[1:] or list(T)
    files = []
    for en in names:
        fn = os.path.join(out, en.lower().replace(",", "").replace(" ", "-")[:40] + ".html")
        open(fn, "w").write(card(T[en])); files.append(fn)
    print(" ".join(files))
