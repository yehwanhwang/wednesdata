"""직업 한 쪽의 Ghost 글 내용(기본 서식만)을 만든다. usage: python3 build_job.py RANK IMAGE_URL > job.json"""
import json, os, re, sys
from families import FAMILIES
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, "..", "wef_roles.json")))
BASE = "/job-outlook/"
PDF = "https://reports.weforum.org/docs/WEF_Future_of_Jobs_Report_2027.pdf"
NOTES = {155: "보고서는 웹 개발자가 줄어드는 주된 이유로 생성형 AI를 꼽았습니다.",
         150: "보고서는 소프트웨어 테스터가 줄어드는 주된 이유로 생성형 AI를 꼽았습니다."}
KO_FIX = {"Devops engineer": "데브옵스 엔지니어"}

def josa(w):
    c = w.rstrip(")）")[-1]
    return "은" if "가" <= c <= "힣" and (ord(c) - 0xAC00) % 28 else "는"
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

T = json.load(open(os.path.join(HERE, "onet", "transit.json")))
BY_EN = {r["en"]: r for r in D}
TIER = {"very close": "아주 가까운 직업", "close": "가까운 직업", "distant": "먼 직업"}
ONET = "https://www.onetcenter.org/database.html"
WHY = {"war": "채용 시장으로 치면 '인재 쟁탈전'입니다. 158개 직업 가운데 30% 넘게 늘어날 것으로 본 직업은 {n_war}개뿐이라, 회사들이 사람을 두고 다툴 가능성이 큽니다.",
       "hot": "채용 시장으로 치면 '대규모 채용 중'입니다. 158개 직업 가운데 20% 이상 늘어날 것으로 본 직업은 {n_hot}개뿐입니다.",
       "up": "채용 시장으로 치면 '꾸준히 채용 중'입니다. 크게 불어나지는 않아도 자리는 계속 늘어난다는 뜻입니다.",
       "flat": "채용 시장으로 치면 '채용 동결'입니다. 새로 생기는 자리와 사라지는 자리가 거의 같아 전체 인원은 거의 그대로입니다.",
       "down_near": "채용 시장으로 치면 '채용 한파'입니다. 다만 하는 일이 비슷하면서 빨리 늘어나는 직업이 가까이에 있어, 지금 경력을 살려서 옮겨 갈 길이 있습니다.",
       "down_far": "채용 시장으로 치면 '채용 한파'입니다. 가장 비슷한 직업들은 함께 줄어들지만, 조금 먼 곳에는 늘어나는 직업이 여럿 있어 직무를 바꿔서 옮겨 갈 수 있습니다.",
       "down_none": "채용 시장으로 치면 '채용 빙하기'입니다. 자리가 줄어드는 데다, 하는 일이 비슷한 직업 가운데 늘어나는 곳이 거의 없습니다."}
WEFK = {"Clear": "옮겨 갈 길이 뚜렷한 직업(clear pathways)", "Stretch": "돌아서 가야 하는 직업(stretch pathways)", "Limited": "옮겨 갈 길이 좁은 직업(limited pathways)"}

def dest_items(rows, tier=True):
    out = []
    for x in rows:
        o = BY_EN[x["en"]]
        tail = f" {pct(o['net'])}" + (f" · {TIER[x['tier']]}" if tier else "")
        out.append([link(ko(o), BASE + slug(o) + "/"), tail])
    return out

def moves(tr):
    """판정에 맞춰 '어디로 옮길까' 섹션(제목, 문단, 목록)을 만든다."""
    k = tr["verdict"]["key"]; picks, far, nearest = tr["picks"], tr["far"], tr["nearest"]
    if k == "down_near":
        if picks:
            return "경력을 살려서 옮길 만한 직업", "하는 일과 필요한 지식·기술이 비슷한 직업 가운데 2032년까지 늘어날 것으로 본 곳입니다.", dest_items(picks)
        return "경력을 살려서 옮길 만한 직업", "2032년까지 늘어날 것으로 본 직업을 하는 일이 비슷한 순서로 골랐습니다.", dest_items(far, tier=False)
    if k == "down_far":
        rows = (picks + far)[:3]
        return "직무를 바꿔서 옮길 만한 직업", "2032년까지 늘어날 것으로 본 직업을 하는 일이 비슷한 순서로 골랐습니다. 지금 하는 일과는 거리가 있어 새로 익혀야 할 것이 많습니다.", dest_items(rows, tier=all(x["tier"] == "distant" for x in rows))
    if k == "down_none":
        return "가장 비슷한 직업도 사정이 비슷합니다", "하는 일이 가장 비슷한 직업 세 곳의 전망입니다.", dest_items(nearest)
    if picks and all(x["net"] > tr["net"] for x in picks):
        return "비슷한 직업 가운데 더 빨리 늘어나는 곳", "하는 일과 필요한 지식·기술이 비슷하면서 증가율이 더 높은 직업입니다.", dest_items(picks)
    return "하는 일이 비슷한 직업", "하는 일이 가장 비슷한 직업 세 곳의 전망입니다.", dest_items(nearest)

def build(rank, image):
    """tags: career-map + internal '#'(slug hash), routes에서 tag:-hash로 목록에서 뺀다."""
    r = D[rank - 1]; name = ko(r); v = r["net"]; tr = T[r["en"]]; vd = tr["verdict"]
    fam, ranks = next((f, rs) for f, rs in FAMILIES if rank in rs)
    if v > 0:   title = f"{name}, 2032년까지 {v}% 증가 전망"; verb = f"{v}% 늘어날"
    elif v < 0: title = f"{name}, 2032년까지 {-v}% 감소 전망"; verb = f"{-v}% 줄어들"
    else:       title = f"{name}, 2032년까지 제자리 전망"; verb = "거의 그대로일"
    line = vd["l1"] + (", " + vd["l2"] if vd["l2"] else "")
    excerpt = f"2032년 {name}의 채용 전망은 '{line}'. 세계 고용주 1,500여 곳의 전망을 채용 시장 말로 옮겼습니다."
    n_hot = sum(1 for x in T.values() if x["verdict"]["key"] in ("hot", "war"))
    n_war = sum(1 for x in T.values() if x["verdict"]["key"] == "war")
    kids = [
        p(f"세계경제포럼(WEF)의 미래 일자리 보고서 2027에서 세계 고용주 1,500여 곳은 {name} 인원이 2027년보다 2032년에 {verb} 것으로 내다봤습니다. 새로 생길 자리는 지금 인원의 약 {r['cre']}%, 사라질 자리는 약 {r['dis']}%입니다."),
        p("채용 시장으로 치면 '채용 한파'입니다. 다만 보고서는 이 직업을, 하는 일이 비슷하면서 빨리 늘어나는 직업으로 옮겨 갈 길이 뚜렷한 직업으로 분류했습니다."
          if vd["key"] == "down_near" and not tr["picks"] else WHY[vd["key"]].format(n_hot=n_hot, n_war=n_war)),
    ]
    if rank in NOTES: kids.append(p(NOTES[rank]))
    head, lead, items = moves(tr)
    kids += [h(head), p(lead), ul(items)]
    if vd["key"] == "down_none" and tr["far"]:
        f0 = BY_EN[tr["far"][0]["en"]]
        kids.append(p("늘어나는 직업 가운데 가장 가까운 곳은 ", link(ko(f0), BASE + slug(f0) + "/"), f"({pct(f0['net'])})인데, 하는 일이 꽤 다른 먼 직업입니다."))
    kids += [h(f"{fam} 직업 {len(ranks)}개의 전망")]
    items = []
    for k in sorted(ranks):
        o = D[k - 1]
        items.append([t(f"{ko(o)} {pct(o['net'])}", 1)] if k == rank else [link(ko(o), BASE + slug(o) + "/"), f" {pct(o['net'])}"])
    src = [["원문: 세계경제포럼(WEF), ", link("<The Future of Jobs Report 2027>", PDF), ", 2026년 12월 3일 발표. 직원 500명 이상 고용주 1,500여 곳, 28개 업종·55개 경제권 조사"],
           ["증감률: 보고서 Figure 2.2(24쪽)의 직업별 2027~2032년 순증감률. 새로 생길 자리에서 사라질 자리를 뺀 값을 2027년 인원에 견준 것입니다. 그림에서 읽은 값이라 0.5%p 안팎 차이가 날 수 있습니다"],
           ["채용 시장 표현: 증감률을 웬즈데이터가 옮긴 말입니다. 30% 이상 증가는 '인재 쟁탈전', 20~29% 증가는 '대규모 채용 중', 3~19% 증가는 '꾸준히 채용 중', 증감이 2% 안쪽이면 '채용 동결', 그보다 크게 줄면 '채용 한파'나 '채용 빙하기'입니다. 실제 채용 공고 수를 센 것이 아닙니다"]]
    if vd["key"].startswith("down"):
        src.append([f"이직 가능성: 보고서 4장(그림 4.7)은 줄어드는 직업을 옮겨 갈 길에 따라 셋으로 나눕니다. {name}은(는) {WEFK[vd['wef']]}으로 분류됐습니다"] if vd.get("wef")
                   else ["이직 가능성: 보고서 4장(표 4.2)의 기준을 웬즈데이터가 그대로 적용해 계산했습니다. 보고서가 직접 분류한 직업은 아닙니다"])
    src += [["비슷한 직업: 보고서 4장과 같은 방법으로, 미국 노동부 ", link("O*NET 31.1", ONET), "의 관련 직업(Related Occupations) 순위를 썼습니다. 5위 안은 아주 가까운 직업, 10위 안은 가까운 직업, 그 밖은 먼 직업입니다. 보고서의 직업을 O*NET 직업에 잇는 표는 공개되지 않아 웬즈데이터가 이름과 직무를 보고 이었고, 보고서의 계산과 다를 수 있습니다. O*NET 31.1 Database(USDOL/ETA)를 CC BY 4.0에 따라 썼고, 웬즈데이터가 가공했습니다"],
            [f"직업 이름과 직업군: 보고서의 영어 이름({r['en']})을 웬즈데이터가 우리말로 옮기고 직업군으로 묶었습니다"]]
    kids += [ul(items),
             h("다른 직업이 궁금하다면"),
             p("직업 이름으로 ", link("검색", "#/search"), "하거나, 158개 직업을 직업군별로 모아 둔 목록에서 찾아보세요."),
             button("158개 직업 전체 보기", BASE + "wef-2027/"),
             HR,
             p("웬즈데이터는 매주 수요일 아침, 커리어 트렌드를 숫자로 읽어 드립니다. 직업별 숫자가 담긴 자료가 나오면 일자리 전망에 더합니다."),
             dict(button("무료로 구독하기", "#/portal/signup/free"), visibility={"web": {"nonMember": True, "memberSegment": "status:free,status:-free"}, "email": {"memberSegment": "status:free,status:-free"}}),
             HR,
             h("숫자의 출처"), ul(src)]
    doc = {"root": {"children": kids, "direction": "ltr", "format": "", "indent": 0, "type": "root", "version": 1}}
    og = f"2032년, {name}{josa(name)} {line}"
    if v < 0:   desc = f"2032년까지 일자리 {-v}% 감소 전망. 옮겨 갈 만한 직업은?"
    elif v > 0: desc = f"2032년까지 일자리 {v}% 증가 전망. 비슷한 직업은?"
    else:       desc = "2032년까지 일자리 제자리 전망. 비슷한 직업은?"
    return {"title": title, "slug": slug(r), "custom_excerpt": excerpt, "lexical": json.dumps(doc, ensure_ascii=False),
            "feature_image": image, "feature_image_alt": f"2032년, {name}{josa(name)} {line}. WEF 미래 일자리 보고서 2027의 전망을 채용 시장 말로 옮긴 카드",
            "og_image": image, "tags": [{"slug": "job-outlook"}, {"slug": "hash"}], "twitter_image": image,
            "og_title": og, "twitter_title": og, "og_description": desc, "twitter_description": desc,
            "meta_title": f"{name} 전망: 2032년까지 {pct(v)} | WEF 미래 일자리 보고서 2027",
            "meta_description": f"{name} 인원은 2027년 대비 2032년 {pct(v)} 전망. 채용 공고로 치면 '{line}'. 옮겨 갈 만한 비슷한 직업도 함께 봅니다."}

if __name__ == "__main__":
    print(json.dumps(build(int(sys.argv[1]), sys.argv[2]), ensure_ascii=False))
