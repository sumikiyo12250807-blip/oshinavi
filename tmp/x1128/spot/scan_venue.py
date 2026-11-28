# -*- coding: utf-8 -*-
# 「売っている枠の県」に当たる会場が、会場の欄に1つも無いカードを数える（抜き打ち 4362・4332・53835・3542 の型）
#  会場→県は、会場1つのカード（県1つ）から覚える。覚えていない会場が欄にあれば、その県は「分からない」＝数えない
import io, json, re, sys, collections
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
TODAY = '2026-11-28'
E = C.load(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read())
PERF = re.compile(r'（([^（）]*?)\s*(?:R9年\s*)?\d{1,2}/\d{1,2}[^（）]*公演）')
def norm(v):
    return re.sub(r'[\s　]', '', v)
vp = collections.defaultdict(collections.Counter)
for e in E:
    v, p = e.get('venue') or '', e.get('prefecture') or ''
    if v and p and '・' not in p and p != '全国' and '／' not in v and not v.startswith('全国ツアー'):
        vp[norm(v)][p] += 1
def vpref(v):
    c = vp.get(norm(v))
    return c.most_common(1)[0][0] if c else None
def live(t):
    return (t.get('date') or '') >= TODAY and not t.get('soldout')
hits, unk = [], 0
for e in E:
    if e.get('genre') == 'new':
        continue
    v = e.get('venue') or ''
    m = re.match(r'全国ツアー（(.*)）$', v)
    vs = m.group(1).split('／') if m else [v]
    vprefs = [vpref(x) for x in vs]
    if None in vprefs:
        unk += 1
        continue
    need = set()
    for t in e.get('tickets') or []:
        if not live(t):
            continue
        mm = PERF.search(t.get('type') or '')
        if mm and mm.group(1) and '・' not in mm.group(1):
            need.add(mm.group(1))
    miss = sorted(p for p in need if p not in set(vprefs))
    if miss:
        hits.append((e['id'], (e.get('name') or '')[:30], miss, v[:80]))
out = io.open('C:/Users/user/oshinavi/tmp/x1128/spot/scan_venue.txt', 'w', encoding='utf-8')
out.write('会場の欄に「売っている枠の県」の会場が無い %d 件（会場の県が分からず数えなかった %d 件）\n' % (len(hits), unk))
for h in hits:
    out.write('id%d %s ｜ 足りない県 %s ｜ %s\n' % h)
out.close()
print(len(hits), unk)
