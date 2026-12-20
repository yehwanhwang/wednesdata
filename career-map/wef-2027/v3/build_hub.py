"""일자리 전망 WEF 2027 전체 목록 글(Ghost 기본 서식). usage: python3 build_hub.py IMAGE_URL > hub.json"""
import json, sys
from build_job import D, T, BY_EN, BASE, PDF, ONET, HR, slug, ko, pct, t, link, p, h, ul, button
from families import FAMILIES

def a(r): return link(ko(r), BASE + slug(r) + "/")
def key(r): return T[r["en"]]["verdict"]["key"]
def rows(k): return [r for r in D if key(r) == k]
def bold(text): return t(text, 1)
def toggle(title, html): return {"type": "toggle", "version": 1, "heading": f'<span style="white-space: pre-wrap;">{title}</span>', "content": html}
SUB = {"web": {"nonMember": True, "memberSegment": "status:free,status:-free"}, "email": {"memberSegment": "status:free,status:-free"}}

def build(image):
    n = {k: len(rows(k)) for k in ("war", "hot", "up", "flat", "down_near", "down_far", "down_none")}
    war, ice = rows("war"), sorted(rows("down_none"), key=lambda r: r["net"])
    web, full = BY_EN["Web developers"], BY_EN["Full stack engineers"]
    kids = [
        p("지금 하는 일을 5년 뒤에도 하고 있을까요? 그때도 회사들은 이 일을 할 사람을 뽑고 있을까요?"),
        p("세계경제포럼(WEF)은 직원 500명 이상인 고용주 1,500여 곳에 2032년까지 어떤 직업의 자리를 늘리고 줄일지 물었습니다. 그 답을 158개 직업마다 채용 시장에서 쓰는 말로 옮겼습니다."),
        p("당신의 직업은 어느 쪽일까요?"),
        button("내 직업 검색하기", "#/search"),
        HR,
        h(f"인재 쟁탈전은 {n['war']}곳입니다"),
        p(f"일자리가 30% 넘게 늘어날 것으로 본 직업은 158개 가운데 {n['war']}개뿐입니다. 보안과 AI, 데이터를 다루는 일이 대부분인데 간호사도 여기에 들어갑니다. ", bold("회사들이 사람을 두고 다툴 가능성이 큰 곳입니다.")),
        ul([[a(r), f" {pct(r['net'])}"] for r in war]),
        HR,
        h(f"채용 빙하기는 {n['down_none']}곳입니다"),
        p(f"반대편에는 자리가 15% 넘게 줄어드는 데다, 하는 일이 비슷한 직업 가운데 늘어나는 곳이 거의 없는 직업 {n['down_none']}개가 있습니다. ", bold("줄어드는 폭보다 옮겨 갈 곳이 마땅치 않다는 점이 더 아픈 곳입니다.")),
        ul([[a(r), f" {pct(r['net'])}"] for r in ice]),
        HR,
        h("줄어든다고 길이 없는 것은 아닙니다"),
        p(a(web), f"는 {-web['net']}% 줄어들 전망이지만, 하는 일이 비슷한 ", a(full), f"는 {full['net']}% 늘어납니다. 이렇게 채용 한파를 맞아도 경력을 살려서 옮겨 갈 길이 있는 직업이 {n['down_near']}개, 직무를 바꿔야 길이 보이는 직업이 {n['down_far']}개입니다."),
        p("직업마다 일자리가 얼마나 늘고 줄어드는지, 옮겨 갈 만한 비슷한 직업은 어디인지 한 쪽씩 담았습니다."),
        HR,
        p("웬즈데이터는 매주 수요일 아침, 통계로 읽은 커리어 트렌드 하나를 메일로 보냅니다. 채용과 연봉, 이직처럼 일하는 사람이 궁금해할 숫자를 고릅니다."),
        dict(button("무료로 구독하기", "#/portal/signup/free"), visibility=SUB),
        HR,
        h("직업군에서 내 직업 찾기"),
        p("직업 이름을 누르면 그 직업의 전망과 옮겨 갈 만한 직업이 나옵니다."),
    ]
    for fam, ranks in FAMILIES:
        lines = []
        for k in sorted(ranks):
            r = D[k - 1]; v = T[r["en"]]["verdict"]
            lines.append(f'<a href="{BASE}{slug(r)}/">{ko(r)}</a> <strong>{v["l1"]}</strong> {pct(r["net"])}')
        kids.append(toggle(f"{fam} {len(ranks)}개", "<p>" + "<br>".join(lines) + "</p>"))
    kids += [
        HR,
        p("직업별 숫자가 담긴 새 자료가 나오면 이 지도에 더합니다."),
        dict(button("무료로 구독하기", "#/portal/signup/free"), visibility=SUB),
        HR,
        h("숫자의 출처"),
        ul([["원문: 세계경제포럼(WEF), ", link("<The Future of Jobs Report 2027>", PDF), ", 2026년 12월 3일 발표. 직원 500명 이상 고용주 1,500여 곳, 28개 업종·55개 경제권 조사"],
            ["증감률: 보고서 Figure 2.2(24쪽)의 직업별 2027~2032년 순증감률. 새로 생길 자리에서 사라질 자리를 뺀 값을 2027년 인원에 견준 것입니다. 그림에서 읽은 값이라 0.5%p 안팎 차이가 날 수 있습니다"],
            [f"채용 시장 표현: 증감률을 웬즈데이터가 옮긴 말입니다. 30% 이상 증가는 '인재 쟁탈전'({n['war']}개), 20~29% 증가는 '대규모 채용 중'({n['hot']}개), 3~19% 증가는 '꾸준히 채용 중'({n['up']}개), 증감이 2% 안쪽이면 '채용 동결'({n['flat']}개), 그보다 크게 줄면 '채용 한파'({n['down_near'] + n['down_far']}개)나 '채용 빙하기'({n['down_none']}개)입니다. 실제 채용 공고 수를 센 것이 아닙니다"],
            ["옮겨 갈 길: 보고서 4장(그림 4.7)은 줄어드는 직업을 옮겨 갈 길이 뚜렷한 직업, 돌아서 가야 하는 직업, 길이 좁은 직업으로 나눕니다. 길이 좁은 직업을 '채용 빙하기'로, 나머지를 '채용 한파'로 옮겼습니다. 보고서가 분류하지 않은 법률 비서는 같은 기준으로 웬즈데이터가 계산했습니다"],
            ["비슷한 직업: 보고서 4장과 같은 방법으로, 미국 노동부 ", link("O*NET 31.1", ONET), "의 관련 직업(Related Occupations) 순위를 썼습니다. 보고서의 직업을 O*NET 직업에 잇는 표는 공개되지 않아 웬즈데이터가 이름과 직무를 보고 이었고, 보고서의 계산과 다를 수 있습니다. O*NET 31.1 Database(USDOL/ETA)를 CC BY 4.0에 따라 썼고, 웬즈데이터가 가공했습니다"],
            ["직업 이름과 직업군: 보고서의 영어 이름을 웬즈데이터가 우리말로 옮기고 14개 직업군으로 묶었습니다"]]),
    ]
    doc = {"root": {"children": kids, "direction": "ltr", "format": "", "indent": 0, "type": "root", "version": 1}}
    title = "내 직업은 2032년까지 늘까, 줄까: WEF 미래 일자리 보고서 2027"
    desc = f"인재 쟁탈전은 {n['war']}개, 채용 빙하기는 {n['down_none']}개. 158개 직업에서 내 직업을 찾아보세요."
    return {"title": title, "slug": "wef-2027", "lexical": json.dumps(doc, ensure_ascii=False),
            "custom_excerpt": f"인재 쟁탈전은 {n['war']}개, 채용 빙하기는 {n['down_none']}개. 세계 고용주 1,500여 곳이 내다본 158개 직업의 2032년입니다.",
            "feature_image": image, "feature_image_alt": "2032년, 내 직업은 채용 중일까? 158개 직업에서 찾기", "feature_image_caption": None,
            "og_image": image, "twitter_image": image, "og_title": title, "twitter_title": title,
            "og_description": desc, "twitter_description": desc,
            "meta_title": "내 직업 전망 찾기: WEF 미래 일자리 보고서 2027 158개 직업",
            "meta_description": "세계경제포럼 미래 일자리 보고서 2027이 내다본 158개 직업의 2032년까지 일자리 증감 전망. 내 직업이 늘어나는지 줄어드는지, 옮겨 갈 만한 직업은 어디인지 확인하세요.",
            "tags": [{"slug": "job-outlook"}]}

if __name__ == "__main__":
    print(json.dumps(build(sys.argv[1]), ensure_ascii=False))
