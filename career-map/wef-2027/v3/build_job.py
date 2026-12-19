"""직업 한 쪽의 Ghost 글 내용(기본 서식만)을 만든다. usage: python3 build_job.py RANK IMAGE_URL > job.json"""
import json, os, re, sys
from families import FAMILIES
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, "..", "wef_roles.json")))
BASE = "/career-map/"
PDF = "https://reports.weforum.org/docs/WEF_Future_of_Jobs_Report_2027.pdf"
NOTES = {155: "보고서는 웹 개발자가 줄어드는 주된 이유로 생성형 AI를 꼽았습니다.",
         150: "보고서는 소프트웨어 테스터가 줄어드는 주된 이유로 생성형 AI를 꼽았습니다."}
KO_FIX = {"Devops engineer": "데브옵스 엔지니어"}

def slug(r): return "wef-2027-" + re.sub(r"[^a-z0-9]+", "-", r["en"].lower()).strip("-")
def ko(r): return KO_FIX.get(r["en"], r["ko"])
def pct(v): return ("+" if v > 0 else "") + f"{v}%"
def t(text, fmt=0): return {"detail": 0, "format": fmt, "mode": "normal", "style": "", "text": text, "type": "extended-text", "version": 1}
def link(text, url): return {"children": [t(text)], "direction": "ltr", "format": "", "indent": 0, "type": "link", "version": 1, "rel": None, "target": None, "title": None, "url": url}
def block(kind, kids, **kw): return dict({"children": [t(x) if isinstance(x, str) else x for x in kids], "direction": "ltr", "format": "", "indent": 0, "type": kind, "version": 1}, **kw)
def p(*k): return block("paragraph", k)
def h(text): return block("extended-heading", [text], tag="h3")
def ul(items): return block("list", [block("listitem", it, value=i + 1) for i, it in enumerate(items)], listType="bullet", start=1, tag="ul")
HR = {"type": "horizontalrule", "version": 1}
def button(text, url): return {"type": "button", "version": 1, "buttonText": text, "alignment": "center", "buttonUrl": url}
ORD = ["", "가장", "두 번째로", "세 번째로", "네 번째로", "다섯 번째로", "여섯 번째로", "일곱 번째로", "여덟 번째로", "아홉 번째로", "열 번째로"]

def build(rank, image):
    """tags: career-map + internal '#'(slug hash), routes에서 tag:-hash로 목록에서 뺀다."""
    r = D[rank - 1]; n = len(D); name = ko(r); v = r["net"]
    fam, ranks = next((f, rs) for f, rs in FAMILIES if rank in rs)
    if v > 0:   title = f"{name}, 2032년까지 {v}% 증가 전망"; verb = f"{v}% 늘어날"
    elif v < 0: title = f"{name}, 2032년까지 {-v}% 감소 전망"; verb = f"{-v}% 줄어들"
    else:       title = f"{name}, 2032년까지 제자리 전망"; verb = "거의 그대로일"
    back = n - rank + 1
    if rank <= 10:   pos = f"{ORD[rank]} 빨리 늘어나는 직업입니다"
    elif back <= 10 and v < 0: pos = f"{ORD[back]} 빨리 줄어드는 직업입니다"
    else:            pos = f"일자리 증가율이 높은 순서로 {rank}위입니다"
    excerpt = f"세계 고용주 1,500여 곳이 내다본 158개 직업 가운데 {pos}."
    kids = [
        p(f"세계경제포럼(WEF)의 미래 일자리 보고서 2027에서 세계 고용주 1,500여 곳은 {name} 인원이 2027년보다 2032년에 {verb} 것으로 내다봤습니다."),
        p(f"새로 생길 자리는 지금 인원의 약 {r['cre']}%, 사라질 자리는 약 {r['dis']}%입니다. 158개 직업 가운데 {pos}."),
    ]
    if rank in NOTES: kids.append(p(NOTES[rank]))
    kids += [h(f"{fam} 직업 {len(ranks)}개와 견주면")]
    items = []
    for k in sorted(ranks):
        o = D[k - 1]
        items.append([t(f"{ko(o)} {pct(o['net'])}", 1)] if k == rank else [link(ko(o), BASE + slug(o) + "/"), f" {pct(o['net'])}"])
    kids += [ul(items),
             h("다른 직업이 궁금하다면"),
             p("직업 이름으로 ", link("검색", "#/search"), "하거나, 158개 직업을 직업군별로 모아 둔 목록에서 찾아보세요."),
             button("158개 직업 전체 보기", BASE + "wef-2027/"),
             HR,
             p("웬즈데이터는 매주 수요일 아침, 커리어 트렌드를 숫자로 읽어 드립니다. 직업별 숫자가 담긴 자료가 나오면 직업 지도에 더합니다."),
             dict(button("무료로 구독하기", "#/portal/signup/free"), visibility={"web": {"nonMember": True, "memberSegment": "status:free,status:-free"}, "email": {"memberSegment": "status:free,status:-free"}}),
             HR,
             h("숫자의 출처"),
             ul([["원문: 세계경제포럼(WEF), ", link("<The Future of Jobs Report 2027>", PDF), ", 2026년 12월 3일 발표. 직원 500명 이상 고용주 1,500여 곳, 28개 업종·55개 경제권 조사"],
                 ["증감률: 보고서 Figure 2.2(24쪽)의 직업별 2027~2032년 순증감률. 새로 생길 자리에서 사라질 자리를 뺀 값을 2027년 인원에 견준 것입니다. 그림에서 읽은 값이라 0.5%p 안팎 차이가 날 수 있고, 순위는 그림에 놓인 순서 그대로입니다"],
                 [f"직업 이름과 직업군: 보고서의 영어 이름({r['en']})을 웬즈데이터가 우리말로 옮기고 직업군으로 묶었습니다"]])]
    doc = {"root": {"children": kids, "direction": "ltr", "format": "", "indent": 0, "type": "root", "version": 1}}
    num = pct(v)
    og = f"{name}, 2032 직업 전망 차트 158개 중 {rank}위"
    return {"title": title, "slug": slug(r), "custom_excerpt": excerpt, "lexical": json.dumps(doc, ensure_ascii=False),
            "feature_image": image, "feature_image_alt": f"2032 직업 전망 차트: {name} 158개 중 {rank}위, 일자리 {pct(v)}. WEF 미래 일자리 보고서 2027",
            "og_image": image, "tags": [{"slug": "career-map"}, {"slug": "hash"}], "twitter_image": image,
            "og_title": og, "twitter_title": og,
            "og_description": f"2032년까지 일자리 {num} 전망. 내 직업은 158개 중 몇 위일까요?", "twitter_description": f"2032년까지 일자리 {num} 전망. 내 직업은 158개 중 몇 위일까요?",
            "meta_title": f"{name} 전망: 2032년까지 {pct(v)} | WEF 미래 일자리 보고서 2027",
            "meta_description": f"{name} 인원은 2027년 대비 2032년 {pct(v)} 전망. {excerpt}"}

if __name__ == "__main__":
    print(json.dumps(build(int(sys.argv[1]), sys.argv[2]), ensure_ascii=False))
