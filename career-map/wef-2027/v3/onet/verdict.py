"""채용 공고 말투 판정. 감소 직업 27개는 WEF 그림 4.7의 분류를 그대로 쓰고, 나머지는 transit 계산으로 매긴다."""
import json
from transit import CW, NET, KO, dests, klass, MED
WEF = {'Clear': ["Material-recording and stock-keeping clerks","Web developers","Bank tellers and related clerks","Software testers","Insurance underwriters","Graphic designers","Recruiters","Survey researchers","Paralegals and legal assistants","Title examiners, abstractors, and searchers","Business services and administration managers","Credit and loans officers","Financial analysts"],
'Stretch': ["Administrative assistants","Customer service workers","Telemarketers","Street and door-to-door sales workers","Executive assistants","Accountants and auditors","Shop salespersons","Finance and insurance clerks"],
'Limited': ["Postal workers","Data entry clerks","Accounting, bookkeeping and payroll clerks","Cashiers","Handicraft workers","Sheet and structural metal workers"]}
W = {a: k for k, v in WEF.items() for a in v}
HOT = 20
def verdict(a):
    n = NET[a]; near = [x for x in dests(a) if x[0] <= 10]
    best = max([x[2] for x in near], default=None)
    if a in W or n < 0:
        k = W.get(a) or klass(a)
        if k == 'Clear':
            return ('down_near', "채용 축소", "옆 팀은 급구" if (best or 0) >= HOT else "옆 팀은 채용 중")
        if k == 'Stretch': return ('down_far', "채용 축소", "옆 건물은 채용 중")
        return ('down_none', "채용 마감 임박", "")
    if n <= 2: return ('flat', "채용 동결", "")
    if n >= HOT: return ('hot', "대규모 채용 중", "")
    if best is not None and best >= HOT: return ('up_near', "채용 중", "옆 팀은 급구")
    return ('up', "꾸준히 채용 중", "")
if __name__ == '__main__':
    import collections
    V = {a: verdict(a) for a in CW}
    c = collections.Counter(v[0] + '|' + v[1] + ' ' + v[2] for v in V.values()); print(c)
    T = json.load(open('transit.json'))
    for a in T: T[a]['verdict'] = {'key': V[a][0], 'l1': V[a][1], 'l2': V[a][2]}
    json.dump(T, open('transit.json', 'w'), ensure_ascii=False, indent=1)
    for a in ["Web developers","Software and applications developers","Data engineers","Legal secretaries","Marketing professionals","Transportation attendants and conductors"]: print(a, V[a])
