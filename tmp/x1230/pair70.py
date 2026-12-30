# -*- coding: utf-8 -*-
# 読むだけ：ツアーのカード（会場2つ以上）と同じぴあの公演ページ（eventCd）を持つ、1公演だけのカードを並べ、枠が全部ツアー側にあるか照らす
import collections, io, json, os, re, sys
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
E = C.load(io.open('index.html', encoding='utf-8', newline='').read())
B = {e['id']: e for e in E}
def pia(u):
    m = re.search(r'pia\.jp/.*?(eventCd|eventBundleCd)=(\w+)', u or '')
    return m.group(1)[5:6] + m.group(2) if m else None
def links(e):
    return [v for k, v in (e.get('links') or {}).items() if isinstance(v, str)]
def shows(e):
    s = set()
    for t in e['tickets']:
        for m in re.finditer(r'（(\D*?)\s*((?:R9年\s*)?\d[^（）]*?)公演）', t.get('type') or ''):
            s.add((m.group(1).strip(), m.group(2).strip()))
    return s
use = collections.defaultdict(set)
for e in E:
    for u in links(e) + [t.get('url') for t in e['tickets']]:
        k = pia(u)
        if k: use[k].add(e['id'])
def key(t):   # 県・公演日・締切・売り切れ・発売日で比べる（券の名前は別に見る）
    m = re.search(r'（(\D*?)\s*((?:R9年\s*)?\d[^（）]*?)公演）', t['type'])
    return (m.group(1).strip() if m else '', m.group(2).strip() if m else '', t.get('date'), bool(t.get('soldout')))
out, same, diff = [], 0, 0
for e in E:
    s = shows(e)
    if len(s) != 1: continue
    ks = {pia(u) for u in links(e) + [t.get('url') for t in e['tickets']]} - {None}
    if not ks: continue
    cand = set().union(*(use[k] for k in ks)) - {e['id']}
    for c in sorted(cand):
        T = B[c]
        if len(shows(T)) < 2: continue
        tk = collections.Counter(key(t) for t in T['tickets'])
        miss = [t for t in e['tickets'] if key(t) not in tk]
        out.append((not miss, e['id'], c, e, T, miss)); same += not miss; diff += bool(miss)
f = io.open('tmp/x1230/pair70.txt', 'w', encoding='utf-8')
for ok, i, c, e, T, miss in sorted(out, key=lambda x: (not x[0], x[2], x[1])):
    ex = [k for k in e if k not in T and k not in ('verified',)]
    f.write('%s %d→%d ｜%s｜%s ⇒ %s｜%s\n' % ('同じ' if ok else '違う', i, c, e['name'][:34], e['dateLabel'][:40], T['name'][:34], T['dateLabel'][:30]))
    f.write('    欄がツアーにない %s ／リンク %s ⇒ %s\n' % (ex, sorted((e.get('links') or {})), sorted((T.get('links') or {}))))
    for t in e['tickets']:
        f.write('    %s %s %s%s\n' % ('✗' if t in miss else '・', t['type'], t.get('date'), ' 売切' if t.get('soldout') else ''))
    if miss:
        pref = {p for p, d in shows(e)}
        for t in T['tickets']:
            if any(p and p in t['type'] for p in pref): f.write('        ツアー側 %s %s%s\n' % (t['type'], t.get('date'), ' 売切' if t.get('soldout') else ''))
f.close()
print('組', len(out), '全部同じ', same, '違う', diff, '1公演のカード', len({x[1] for x in out}), 'ツアー', len({x[2] for x in out}))
json.dump([[x[1], x[2], x[0]] for x in out], io.open('tmp/x1230/pair70.json', 'w', encoding='utf-8'))
