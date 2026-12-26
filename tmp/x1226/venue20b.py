# -*- coding: utf-8 -*-
# venue20 で混ざった県名だけの「会場」を外す／発売日を過ぎたのに締切の無い枠を売り場ごとに数える
import collections, io, json, os, re, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
P = r'(?:北海道|東京都|京都府|大阪府|[一-龥]{2,3}県)'
IDS = {693, 1334, 5371, 49290, 53766}
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'venue20b'); os.close(fd); break
    except FileExistsError:
        time.sleep(3)
try:
    h = io.open('index.html', encoding='utf-8', newline='').read(); L = C.load(h)
    for e in L:
        if e['id'] in IDS:
            v = re.sub(r'／%s(?:/%s)*(?=／|）|$)' % (P, P), '', e['venue'])
            print(e['id'], len(e['venue']), '→', len(v), v[-160:]); e['venue'] = v
    s, end, _ = C.locate(h); x = h[:s] + C.dump(L, C.is_compact(h), '\r\n') + h[end:]
    assert '\r\r\n' not in x and x.rstrip().endswith('</html>')
    io.open('index.html', 'w', encoding='utf-8', newline='').write(x)
finally:
    os.remove(LK)
g = collections.defaultdict(set); n = collections.Counter()
for e in L:
    for t in e['tickets']:
        if t.get('startDate') and t['startDate'] < '2026-12-26' and t['type'].endswith('発売') and t['date'] == t['startDate'] and not t.get('soldout') and e['date'] >= '2026-12-26':
            u = t.get('url') or next((x for x in e['links'].values() if x), '') or ''
            k = re.sub(r'https?://([^/]+)/.*', r'\1', u); g[k].add(e['id']); n[k, t['startDate'][:7]] += 1
for k, v in g.items():
    print(k, len(v), 'カード', {m[1]: c for m, c in n.items() if m[0] == k})
json.dump({k: sorted(v) for k, v in g.items()}, io.open('tmp/x1226/nodeadline.json', 'w'))
