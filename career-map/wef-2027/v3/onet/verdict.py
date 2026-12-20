"""채용 공고 말투 판정. 감소 직업 27개는 WEF 그림 4.7의 분류를 그대로 쓰고, 나머지는 transit 계산으로 매긴다."""
import json
from transit import CW, NET, KO, dests, klass, MED
WEF = {'Clear': ["Material-recording and stock-keeping clerks","Web developers","Bank tellers and related clerks","Software testers","Insurance underwriters","Graphic designers","Recruiters","Survey researchers","Paralegals and legal assistants","Title examiners, abstractors, and searchers","Business services and administration managers","Credit and loans officers","Financial analysts"],
'Stretch': ["Administrative assistants","Customer service workers","Telemarketers","Street and door-to-door sales workers","Executive assistants","Accountants and auditors","Shop salespersons","Finance and insurance clerks"],
'Limited': ["Postal workers","Data entry clerks","Accounting, bookkeeping and payroll clerks","Cashiers","Handicraft workers","Sheet and structural metal workers"]}
W = {a: k for k, v in WEF.items() for a in v}
HOT = 20
WAR = 30
def verdict(a):
    """(key, 판정, 이직 줄). 감소 직업의 이직 줄은 WEF 분류(Clear/Stretch/Limited)를 따른다."""
    n = NET[a]
    if abs(n) <= 2: return ('flat', "채용 동결", "")  # ±2% 안은 늘었다 줄었다 하기 어려움(WEF 감소 분류여도)
    if n < 0:
        k = W.get(a) or klass(a)
        if k == 'Clear': return ('down_near', "채용 한파", "경력 살려서 이직 가능")
        if k == 'Stretch': return ('down_far', "채용 한파", "직무 바꿔서 이직 가능")
        return ('down_none', "채용 빙하기", "")
    if n >= WAR: return ('war', "인재 쟁탈전", "")
    if n >= HOT: return ('hot', "대규모 채용 중", "")
    return ('up', "꾸준히 채용 중", "")
if __name__ == '__main__':
    import collections
    V = {a: verdict(a) for a in CW}
    c = collections.Counter(v[0] + '|' + v[1] + ' ' + v[2] for v in V.values()); print(c)
    T = json.load(open('transit.json'))
    for a in T: T[a]['verdict'] = {'key': V[a][0], 'l1': V[a][1], 'l2': V[a][2], 'wef': W.get(a)}
    json.dump(T, open('transit.json', 'w'), ensure_ascii=False, indent=1)
