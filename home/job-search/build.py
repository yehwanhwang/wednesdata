"""terms.txt와 직업 158개 자료를 합쳐 검색창이 읽는 jobs.json을 만든다.
usage: python3 build.py wef_roles.json transit.json   (두 파일은 브랜치 claude/project-thread-aedsbc의 career-map/wef-2027/에 있다)"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
KO_FIX = {"Devops engineer": "데브옵스 엔지니어"}

def slug(en):
    return "wef-2027-" + re.sub(r"[^a-z0-9]+", "-", en.lower()).strip("-")

def norm(s):
    return re.sub(r"[\s·,./()&\-]+", "", s.lower())

def main(roles_path, transit_path):
    roles = json.load(open(roles_path, encoding="utf-8"))
    transit = json.load(open(transit_path, encoding="utf-8"))
    jobs = [[KO_FIX.get(r["en"], r["ko"]), slug(r["en"]), r["net"], transit[r["en"]]["verdict"]["l1"]] for r in roles]

    # 이름표 하나에 [보이는 이름, 직업 번호들, 1=같은 일 / 0=가까운 직업]. 직접 적은 terms.txt가 보고서 별칭보다 앞선다.
    terms, seen = [], {}
    def add(term, nums, same):
        k = norm(term)
        if k in seen:
            return False
        seen[k] = 1
        terms.append([term, [n - 1 for n in nums], same])
        return True

    for no, line in enumerate(open(os.path.join(HERE, "terms.txt"), encoding="utf-8"), 1):
        line = line.split("#")[0].strip()
        if not line:
            continue
        m = re.match(r"^(.*?)\s*([=~!])\s*([\d, ]*)$", line)
        assert m, f"{no}번째 줄을 읽을 수 없습니다: {line}"
        nums = [int(x) for x in m[3].replace(" ", "").split(",") if x]
        assert all(1 <= n <= len(jobs) for n in nums) and bool(nums) == (m[2] != "!"), f"{no}번째 줄의 번호를 확인하세요: {line}"
        for term in m[1].split(","):
            if not add(term.strip(), nums, 1 if m[2] == "=" else 0):
                print(f"겹치는 이름(먼저 나온 것을 씀): {term.strip()} ({no}번째 줄)", file=sys.stderr)
    for i, r in enumerate(roles, 1):
        for a in r["alias"]:
            add(a, [i], 1)

    out = os.path.join(HERE, "jobs.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump({"jobs": jobs, "terms": terms}, f, ensure_ascii=False, separators=(",", ":"))
    print(f"직업 {len(jobs)}개, 이름 {len(terms)}개, {os.path.getsize(out):,}바이트")

if __name__ == "__main__":
    main(*sys.argv[1:3])
