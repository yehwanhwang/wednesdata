"""직업 지도 카드: 노란 바탕에 "2032년, {직업}은/는" + 판정 두 줄, 아래에 로고와 '내 직업은 어떨까? →'."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(os.path.join(HERE, "onet", "transit.json")))
F = "file://" + os.path.join(HERE, "fonts")
INK = "#1B1B1B"; YEL = "#FFCC00"

def josa(w):
    c = w.rstrip(")）")[-1]
    return "은" if "가" <= c <= "힣" and (ord(c) - 0xAC00) % 28 else "는"

def card(p, top=None, cta="내 직업은 어떨까? →"):
    v = p["verdict"]; name = p["ko"]; RULE = 630 - 52 - 26 - 46 - 4
    top = top or f"2032년, {name}{josa(name)}"
    two = False  # 이직 줄은 카드에 넣지 않고 미리보기 제목으로 보낸다(12-20)
    sub = f'<div class="l2">{v["l2"]}</div>' if two else ""
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Spoqa;src:url('{F}/SpoqaHanSansNeo-Bold.otf');font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}} body{{font-family:Spoqa;-webkit-font-smoothing:antialiased}}
#c{{position:relative;width:1200px;height:630px;background:{YEL};color:{INK};overflow:hidden}}
.main{{position:absolute;left:72px;right:72px;top:0;height:{RULE}px;display:flex;flex-direction:column;justify-content:center}}
.top{{font-size:84px;font-weight:700;letter-spacing:-.035em;white-space:nowrap;line-height:1.1}}
.l1{{font-size:{150 if two else 176}px;font-weight:700;letter-spacing:-.05em;line-height:1.08;white-space:nowrap;margin-top:10px;margin-left:-6px}}
.l2{{font-size:74px;font-weight:700;letter-spacing:-.035em;line-height:1.1;white-space:nowrap;margin-top:12px}}
.ft{{position:absolute;left:72px;right:72px;bottom:52px;display:flex;align-items:center;justify-content:space-between;border-top:4px solid {INK};padding-top:26px}}
.ft b{{font-size:34px;font-weight:700;letter-spacing:-.02em}}
.ft span{{font-size:34px;font-weight:700;letter-spacing:-.02em}}
</style></head><body><div id="c"><div class="main" style="transform:translateY({10 if two else 15}px)"><div class="top">{top}</div><div class="l1">{v["l1"]}</div>{sub}</div>
<div class="ft"><b>웬즈데이터</b><span>{cta}</span></div></div><script>
document.querySelectorAll('.top').forEach(e=>{{let s=84;while(e.scrollWidth>1056&&s>40){{s-=2;e.style.fontSize=s+'px'}}}})
document.querySelectorAll('.l1').forEach(e=>{{let s=parseFloat(getComputedStyle(e).fontSize);while(e.scrollWidth>1062&&s>80){{s-=4;e.style.fontSize=s+'px'}}}})
</script></body></html>"""

if __name__ == "__main__":
    out = os.path.join(HERE, "cards_g"); os.makedirs(out, exist_ok=True)
    files = []
    for en in sys.argv[1:] or list(T):
        fn = os.path.join(out, en.lower().replace(",", "").replace(" ", "-")[:40] + ".html")
        open(fn, "w").write(card(T[en])); files.append(fn)
    hub = os.path.join(out, "hub.html")
    open(hub, "w").write(card({"ko": "", "verdict": {"l1": "쟁탈전? 빙하기?", "l2": ""}}, top="2032년, 내 직업은", cta="158개 직업에서 찾기 →"))
    print(" ".join(files + [hub]))
