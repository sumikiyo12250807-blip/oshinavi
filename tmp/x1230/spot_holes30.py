# 抜き打ちで見つけた穴がほかにもないか数える（見るだけ・書かない）
import io, os, re, sys, collections
R = 'C:/Users/user/oshinavi/'; sys.path.insert(0, R + 'tools')
import compact_events as C
T = '2026-12-30'
E = C.load(io.open(R + 'index.html', encoding='utf-8', newline='').read())
live = [e for e in E if (e.get('date') or '') >= T]
def key(u):
    m = re.search(r'event(?:Bundle)?Cd=(\w+)', u or '') or re.search(r'eplus\.jp/sf/detail/(\d{6})', u or '')
    return m and m.group(1)
idx = collections.defaultdict(set)
for e in live:
    for u in [t.get('url') for t in e.get('tickets') or []] + list((e.get('links') or {}).values()):
        k = key(u)
        if k: idx[k].add(e['id'])
by = {e['id']: e for e in live}
print('■ CoRich のカードの「ほかの売り場」が、別のカードにもう載っている')
n = 0
for e in live:
    hit = set()
    for o in e.get('_otherVendors') or []:
        k = key(o.get('url'))
        if k: hit |= idx.get(k, set()) - {e['id']}
    for h in sorted(hit):
        b = by[h]; n += 1
        print(e['id'], e['name'][:30], e['date'], e.get('venue', '')[:18], '⇔', h, b['name'][:30], b['date'], b.get('venue', '')[:18], b['genre'])
print('計', n)
emp = [e for e in live if not (e.get('prefecture') or '').strip()]
print('■ 県が空', len(emp), collections.Counter('new' if e['genre'] == 'new' else '振り分け済み' for e in emp))
for e in emp[:60]: print(e['id'], e['genre'], e['name'][:30], '｜', e.get('venue'))
print('■ 中身の分からない枠名（●予約 16,000円 の形）', sum(1 for e in live for t in e['tickets'] if re.match(r'●予約 [\d,]+円', t['type'])), '枠')
print('鍵', os.path.exists(R + 'tmp/x1112/index.lock'))
