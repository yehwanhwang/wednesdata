"""직업 지도 카드: 2032년 채용 공고 말투 판정 한 줄만 크게."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
_T = os.path.join(HERE, "onet", "transit.json")
T = json.load(open(_T))
F = "file://" + os.path.join(HERE, "fonts")
INK = "#1B1B1B"; YEL = "#FFCC00"; UP = "#14905A"; DN = "#E0393E"; GR = "#7A7A7A"
COL = {"hot": UP, "up": UP, "up_near": UP, "flat": GR, "down_near": DN, "down_far": DN, "down_none": DN}

def card(p):
    W, H, P = 1200, 630, 64
    v = p["verdict"]; c = COL[v["key"]]
    two = bool(v["l2"])
    l1 = v["l1"] + ("," if two else "")
    size = 128 if two else 156
    body = f'<div class="v" style="font-size:{size}px"><div style="color:{c}">{l1}</div>' + (f'<div>{v["l2"]}</div>' if two else "") + "</div>"
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Spoqa;src:url('{F}/SpoqaHanSansNeo-Medium.otf');font-weight:500}}
@font-face{{font-family:Spoqa;src:url('{F}/SpoqaHanSansNeo-Bold.otf');font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}} body{{font-family:Spoqa;-webkit-font-smoothing:antialiased}}
#c{{position:relative;width:{W}px;height:{H}px;background:#fff;color:{INK};overflow:hidden}}
.hd{{height:136px;background:{INK};color:#fff;padding:0 {P}px;display:flex;align-items:center;gap:22px}}
.hd b{{font-size:68px;font-weight:700;color:{YEL};letter-spacing:-.03em}}
.hd .n{{flex:1;font-size:58px;font-weight:700;letter-spacing:-.03em;white-space:nowrap;overflow:hidden}}
.bd{{height:402px;display:flex;align-items:center;padding:0 {P}px}}
.v{{font-weight:700;letter-spacing:-.045em;line-height:1.14;white-space:nowrap}}
.ft{{position:absolute;left:0;bottom:0;width:{W}px;height:92px;background:{INK};display:flex;align-items:center;justify-content:space-between;padding:0 {P}px}}
.ft span{{font-size:28px;font-weight:700;color:{YEL}}}
</style></head><body><div id="c">
<div class="hd"><b>2032</b><div class="n">{p["ko"]}</div></div>
<div class="bd">{body}</div>
<div class="ft"><img src="{F}/wednesdata_logo_w_v2.1.png" style="height:58px"><span>내 직업은 채용 중일까? →</span></div>
</div><script>
document.querySelectorAll('.hd .n').forEach(e=>{{let s=58;while(e.scrollWidth>e.clientWidth&&s>30){{s-=2;e.style.fontSize=s+'px'}}}})
</script></body></html>"""

if __name__ == "__main__":
    out = os.path.join(HERE, "cards_g"); os.makedirs(out, exist_ok=True)
    files = []
    for en in sys.argv[1:] or list(T):
        fn = os.path.join(out, en.lower().replace(",", "").replace(" ", "-")[:40] + ".html")
        open(fn, "w").write(card(T[en])); files.append(fn)
    print(" ".join(files))
