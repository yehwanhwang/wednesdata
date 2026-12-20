"""직업 지도 카드: 노란 바탕에 2032년 채용 공고 말투 판정만 크게, 이직 줄은 작게."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
_T = os.path.join(HERE, "onet", "transit.json")
T = json.load(open(_T))
F = "file://" + os.path.join(HERE, "fonts")
INK = "#1B1B1B"; YEL = "#FFCC00"; UP = "#14905A"; DN = "#E0393E"; GR = "#7A7A7A"

def card(p):
    W, H, P = 1200, 630, 64
    v = p["verdict"]
    two = bool(v["l2"])
    body = (f'<div><div class="v" style="font-size:{150 if two else 164}px">{v["l1"]}</div>'
            + (f'<div class="v2">{v["l2"]}</div>' if two else "") + "</div>")
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Spoqa;src:url('{F}/SpoqaHanSansNeo-Medium.otf');font-weight:500}}
@font-face{{font-family:Spoqa;src:url('{F}/SpoqaHanSansNeo-Bold.otf');font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}} body{{font-family:Spoqa;-webkit-font-smoothing:antialiased}}
#c{{position:relative;width:{W}px;height:{H}px;background:{YEL};color:{INK};overflow:hidden}}
.hd{{padding:54px {P}px 0;display:flex;align-items:baseline;gap:18px;font-size:54px;font-weight:700;letter-spacing:-.03em;white-space:nowrap}}
.hd .n{{flex:1;overflow:hidden}}
.bd{{height:{H - 92 - 118}px;display:flex;align-items:center;padding:0 {P}px 14px}}
.v{{font-weight:700;letter-spacing:-.045em;line-height:1.1;white-space:nowrap}}
.v2{{font-size:76px;font-weight:700;letter-spacing:-.035em;line-height:1.1;white-space:nowrap;margin-top:14px}}
.ft{{position:absolute;left:0;bottom:0;width:{W}px;height:92px;background:{INK};display:flex;align-items:center;justify-content:space-between;padding:0 {P}px}}
.ft span{{font-size:28px;font-weight:700;color:{YEL}}}
</style></head><body><div id="c">
<div class="hd"><span>2032</span><div class="n">{p["ko"]}</div></div>
<div class="bd">{body}</div>
<div class="ft"><img src="{F}/wednesdata_logo_w_v2.1.png" style="height:58px"><span>내 직업은 채용 중일까? →</span></div>
</div><script>
document.querySelectorAll('.hd .n').forEach(e=>{{let s=54;while(e.scrollWidth>e.clientWidth&&s>30){{s-=2;e.style.fontSize=s+'px'}}}})
</script></body></html>"""

if __name__ == "__main__":
    out = os.path.join(HERE, "cards_g"); os.makedirs(out, exist_ok=True)
    files = []
    for en in sys.argv[1:] or list(T):
        fn = os.path.join(out, en.lower().replace(",", "").replace(" ", "-")[:40] + ".html")
        open(fn, "w").write(card(T[en])); files.append(fn)
    print(" ".join(files))
