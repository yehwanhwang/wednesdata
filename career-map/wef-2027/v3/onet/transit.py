import csv, json, sys, statistics
sys.path.insert(0, '/home/user/cm2/onet'); from crosswalk import CW
DB = '/tmp/onet/db/'
D = json.load(open('/mnt/project-files/2026-12-career-map/wef-2027/wef_roles.json'))
NET = {d['en']: d['net'] for d in D}
REL = {}
for r in list(csv.reader(open(DB + 'Related Occupations.txt'), delimiter='\t'))[1:]:
    REL.setdefault(r[0], {})[r[1]] = int(r[3])
MISS = None
def pair(a, b, mode):
    ranks = []
    for ca in CW[a]:
        rs = [REL.get(ca, {}).get(cb) for cb in CW[b] if cb != ca]
        rs = [x for x in rs if x]
        ranks.append(min(rs) if rs else None)
    found = [x for x in ranks if x]
    if not found: return None
    if mode == 'found': return statistics.mean(found)
    if mode == 'min': return min(found)
    return statistics.mean([x if x else 21 for x in ranks])
def dests(a, mode='found'):
    out = []
    for b in CW:
        if b == a: continue
        r = pair(a, b, mode)
        if r is not None: out.append((r, b, NET[b]))
    return sorted(out)
def tier(r): return 'very close' if r <= 5 else 'close' if r <= 10 else 'distant'
MED = 9.2
def klass(a, mode='found'):
    ds = dests(a, mode)
    if any(r <= 10 and n >= MED for r, b, n in ds): return 'Clear'
    if sum(1 for r, b, n in ds if n > 0) >= 3: return 'Stretch'
    return 'Limited'

KO = {d['en']: d['ko'] for d in D}
def plan(a):
    """카드·쪽에 쓸 환승 정보. near = 순위 평균 10 이하."""
    ds = dests(a)
    near = [x for x in ds if x[0] <= 10]
    grow = sorted([x for x in near if x[2] > 0], key=lambda x: (x[0] > 5, -x[2]))
    if NET[a] > 0:
        grow = [x for x in grow if x[2] > NET[a]] or grow
    far = [x for x in ds if x[0] > 10 and x[2] > 0]
    row = lambda x: {"en": x[1], "ko": KO[x[1]], "net": x[2], "r": round(x[0], 1), "tier": tier(x[0])}
    return {"en": a, "ko": KO[a], "net": NET[a],
            "picks": [row(x) for x in grow[:3]],
            "far": [row(x) for x in sorted(far, key=lambda x: x[0])[:3]],
            "nearest": [row(x) for x in ds[:3]],
            "n_related": len(ds), "n_near": len(near),
            "n_near_fast": sum(1 for x in near if x[2] >= MED)}
if __name__ == '__main__':
    json.dump({a: plan(a) for a in CW}, open('transit.json', 'w'), ensure_ascii=False, indent=1)
