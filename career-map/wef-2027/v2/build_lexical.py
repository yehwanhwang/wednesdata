"""Ghost lexical for the WEF 2027 career-map post, using Ghost's own cards only (no HTML card).
usage: python3 build_lexical.py urls.json > post.json   (urls.json maps image keys -> uploaded Ghost URLs)"""
import html
import json
import sys
from slides import D
from families import FAMILIES

U = json.load(open(sys.argv[1]))
BYRANK = {r["rank"]: r for r in D}


def t(text, fmt=0):
    return {"detail": 0, "format": fmt, "mode": "normal", "style": "", "text": text, "type": "extended-text", "version": 1}


def link(text, url):
    return {"children": [t(text)], "direction": "ltr", "format": "", "indent": 0, "type": "link", "version": 1,
            "rel": None, "target": None, "title": None, "url": url}


def p(*parts):
    kids = [t(x) if isinstance(x, str) else x for x in parts]
    return {"children": kids, "direction": "ltr", "format": "", "indent": 0, "type": "paragraph", "version": 1}


def h(text, tag="h3"):
    return {"children": [t(text)], "direction": "ltr", "format": "", "indent": 0, "type": "extended-heading", "version": 1, "tag": tag}


def li(*parts, i=1):
    kids = [t(x) if isinstance(x, str) else x for x in parts]
    return {"children": kids, "direction": "ltr", "format": "", "indent": 0, "type": "listitem", "version": 1, "value": i}


def ul(items):
    return {"children": [li(*it, i=n + 1) for n, it in enumerate(items)], "direction": "ltr", "format": "", "indent": 0,
            "type": "list", "version": 1, "listType": "bullet", "start": 1, "tag": "ul"}


def img(key, alt, w, hgt):
    return {"type": "image", "version": 1, "src": U[key], "width": w, "height": hgt, "title": "", "alt": alt,
            "caption": "", "cardWidth": "regular", "href": ""}


def callout(inner_html):
    return {"type": "callout", "version": 1, "calloutText": inner_html, "calloutEmoji": "", "backgroundColor": "grey"}


def toggle(heading, content_html):
    return {"type": "toggle", "version": 1, "heading": heading, "content": content_html}


def pct(v):
    return ("+" if v > 0 else "") + f"{v}%"


def family_toggle(name, ranks):
    rows = sorted((BYRANK[r] for r in ranks), key=lambda r: r["rank"])
    lines = [f'{html.escape(r["ko"])} <strong>{pct(r["net"])}</strong> · {r["rank"]}위' for r in rows]
    return toggle(f"<span style=\"white-space: pre-wrap;\">{html.escape(name)} {len(rows)}개</span>",
                  "<p>" + "<br>".join(lines) + "</p>")


grow = sum(1 for r in D if r["net"] > 0)
fall = sum(1 for r in D if r["net"] < 0)
flat = sum(1 for r in D if r["net"] == 0)
assert (grow, fall, flat) == (128, 26, 4)

PDF = "https://reports.weforum.org/docs/WEF_Future_of_Jobs_Report_2027.pdf"
children = [
    p("세계경제포럼(WEF)이 12월 3일 내놓은 미래 일자리 보고서 2027은 세계 고용주 1,500여 곳에 158개 직업의 인원이 2032년까지 얼마나 늘거나 줄지 물었습니다."),
    p("158개 가운데 128개는 늘고 26개는 줄며, 4개는 지금과 비슷하다는 답이 나왔습니다. 빨리 느는 쪽에는 보안·AI·데이터 직업이, 빨리 주는 쪽에는 사무직이 몰려 있습니다."),
    callout('<p><b><strong style="white-space: pre-wrap;">이렇게 읽어요</strong></b><br><span style="white-space: pre-wrap;">증감률은 2027년 인원에 견줘 2032년까지 새로 생길 자리에서 사라질 자리를 뺀 몫입니다. 보고서 그림에서 읽은 값이라 1%p 안팎 차이가 날 수 있습니다.</span></p>'),
    h("빨리 늘어날 직업 15"),
    img("b1_top15", "빨리 늘어날 직업 15개의 2032년까지 인원 증감률. 보안 관리 전문가 +44%, 공정 자동화 전문가 +43%, AI·머신러닝 전문가 +38%, 간호사 +33% 등", 2160, 2652),
    p("위쪽은 보안·AI·데이터 직업이 차지했습니다. 돌봄 직업으로는 간호사가 유일하게 15위 안에 들었습니다."),
    h("빨리 줄어들 직업 15"),
    img("b2_bottom15", "빨리 줄어들 직업 15개의 2032년까지 인원 증감률. 우편 업무 종사자 -30%, 데이터 입력 사무원 -26%, 웹 개발자 -22% 등", 2160, 2652),
    p("데이터 입력, 자재·재고 기록, 회계·경리, 행정 보조 같은 사무직이 대부분인데, 그 사이에 웹 개발자와 소프트웨어 테스터가 들어 있습니다. 보고서는 두 직업이 줄어드는 주된 이유로 생성형 AI를 꼽았습니다."),
    h("같은 개발자라도 갈립니다"),
    img("b3_devs", "개발 직업 8개의 2032년까지 인원 증감률. 풀스택 엔지니어 +32%, 데이터 엔지니어 +23%, 소프트웨어·앱 개발자 +7%, 소프트웨어 테스터 -16%, 웹 개발자 -22%", 2160, 2442),
    p("풀스택 엔지니어는 +32%로 늘고 웹 개발자는 -22%로 줄어듭니다. 소프트웨어·앱 개발자는 +7%로 158개 가운데 89위, 한가운데쯤입니다."),
    h("158개 전체에서 내 직업 찾기"),
    p("직업군을 눌러 펼쳐 보세요. 순위는 158개 가운데 빨리 늘어나는 순서입니다. 직업 이름은 보고서의 영어 이름을 우리말로 옮겼고, 직업군은 웬즈데이터가 묶었습니다."),
] + [family_toggle(n, rs) for n, rs in FAMILIES] + [
    {"type": "horizontalrule", "version": 1},
    p("웬즈데이터는 매주 수요일 아침, 커리어 트렌드를 숫자로 읽어 드립니다. 직업별 숫자가 담긴 자료가 나오면 이 직업 지도에 한 편씩 더합니다."),
    {"type": "button", "version": 1, "buttonText": "무료로 구독하기", "alignment": "center", "buttonUrl": "#/portal/signup/free",
     "visibility": {"web": {"nonMember": True, "memberSegment": "status:free,status:-free"}, "email": {"memberSegment": "status:free,status:-free"}}},
    {"type": "horizontalrule", "version": 1},
    h("숫자의 출처"),
    ul([
        ("원문: 세계경제포럼(WEF), ", link("<The Future of Jobs Report 2027>", PDF), ", 2026년 12월 3일 발표. 직원 500명 이상 고용주 1,500여 곳, 28개 업종·55개 경제권 조사"),
        ("증감률: 보고서 Figure 2.2(24쪽)의 158개 직업별 2027~2032년 순증감률(새로 생길 자리 − 사라질 자리, 2027년 인원 대비). 그림에 숫자가 없어 막대 위치를 읽은 뒤 본문에 나온 값 14개로 눈금을 맞췄습니다",),
        ("웹 개발자·소프트웨어 테스터가 줄어드는 이유: 보고서 30쪽",),
        ("직업 이름과 직업군: 영어 이름을 웬즈데이터가 우리말로 옮기고, 158개를 직업군 14개로 묶었습니다",),
    ]),
]

doc = {"root": {"children": children, "direction": "ltr", "format": "", "indent": 0, "type": "root", "version": 1}}
print(json.dumps({"lexical": json.dumps(doc, ensure_ascii=False)}, ensure_ascii=False))
