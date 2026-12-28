# 読むだけ：今日(12/28)までに発売したのに「発売」のまま締切の書いていない枠を売り場ごとに
import io, os, re, sys, collections
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
s = io.open('index.html', encoding='utf-8', newline='').read()
a, b, E = C.locate(s); R = collections.defaultdict(list)
for e in E:
    for t in e['tickets']:
        m = re.search(r'(\d+)/(\d+)(?:[（(].[)）])? ?(\d+:\d\d)?発売$', t['type'])
        if m and (t.get('startDate') or '9') <= '2026-12-28' and not t.get('soldout'):
            u = str(t.get('url') or e.get('url')); h = re.sub(r'https?://([^/]+).*', r'\1', u)
            R[h].append((m.group(3) or '', e['id'], e['name'][:30], t['type'], t['date'], u[:110]))
for h, v in sorted(R.items()):
    print('■', h, len(v))
    for x in sorted(v): print('  ', *x)
print('カード', len(E))
