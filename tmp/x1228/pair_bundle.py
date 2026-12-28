# 同じ日・同じ会場・同じ出演者で、ぴあの「まとめページ」と「1公演のページ」に分かれているカードの組を数える（読むだけ）
import io, os, re, sys, json, collections
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
out = io.open('tmp/x1228/pair_bundle.txt', 'w', encoding='utf-8')
s = io.open('index.html', encoding='utf-8', newline='').read(); E = C.locate(s)[2]
n = lambda x: re.sub(r'[\s　・／/（）()]', '', re.sub(r'\([^)]*\)', '', x or '')).lower()
def cds(e):
    u = json.dumps(e, ensure_ascii=False); return set(re.findall(r'eventCd=(\d+)', u)), set(re.findall(r'eventBundleCd=(\w+)', u))
G = collections.defaultdict(list)
for e in E:
    if e['date'] >= '2026-12-29' and e.get('venue') and not e.get('endDate'): G[e['date'], n(e['venue'])].append(e)
P = []
for k, v in G.items():
    for i in range(len(v)):
        for j in range(i + 1, len(v)):
            a, b = v[i], v[j]; x, y = n(a['artist']), n(b['artist'])
            if not x or not (x == y or (min(len(x), len(y)) >= 3 and (x in y or y in x))): continue
            (c1, b1), (c2, b2) = cds(a), cds(b)
            if (c1 and not b1 and b2 and not c2) or (b1 and not c1 and c2 and not b2): P.append((a, b))
out.write('組 %d\n' % len(P))
for a, b in P:
    out.write('■ %s %s\n' % (a['date'], a['venue'][:30]))
    for e in (a, b): out.write('  %d｜%s｜%s｜%s｜%s\n' % (e['id'], e['artist'][:30], e['name'][:50], e['dateLabel'][:40], ' / '.join(t['type'] + ('[売切]' if t.get('soldout') else '') for t in e['tickets'])[:170]))
out.close()
