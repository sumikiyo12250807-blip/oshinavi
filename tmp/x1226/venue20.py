# -*- coding: utf-8 -*-
# 番人 gate_fields V-：公演を足したのに会場の欄にその県の会場が無い分 → ぴあのページの行（県・会場）から足す（消さない）
import io, json, os, re, subprocess, sys, time, unicodedata
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
IDS = [356, 693, 1334, 5360, 5371, 31148, 39932, 41504, 43278, 46165, 49290, 51759, 51842, 52356, 52363, 53766, 55864, 56954, 60985, 66580, 68130]
nk = lambda s: unicodedata.normalize('NFKC', s or '').strip()
kk = lambda s: re.sub(r'[\s・()「」\-]', '', nk(s)).lower()
E = {e['id']: e for e in C.load(io.open('index.html', encoding='utf-8', newline='').read())}
add = {}
for i in IDS:
    e = E[i]
    r = subprocess.run([sys.executable, 'tools/pia_tickets.py', e['links']['pia'], '--all', '--json'], capture_output=True)
    try:
        rows = json.loads(r.stdout.decode('utf-8', 'replace'))
    except Exception:
        print(i, '読めない'); continue
    by = {}
    for x in rows:
        if (x.get('perf_end') or x.get('perfdate') or '') >= '2026-12-26' and x.get('venue') and x.get('pref'):
            by.setdefault(x['pref'], []).append(nk(x['venue']))
    miss = []
    for p, vs in by.items():
        vs = list(dict.fromkeys(vs))
        if not any(kk(v) in kk(e['venue']) or kk(v)[:8] in kk(e['venue']) for v in vs):
            miss += [re.sub(r'^%s・' % re.sub('[都府県]$', '', p), '', v) for v in vs]
    if miss:
        add[i] = miss
    print(i, e['name'][:24], '足す', miss, '／ページの県', list(by))
    time.sleep(1.5)
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'venue20'); os.close(fd); break
    except FileExistsError:
        time.sleep(3)
try:
    h = io.open('index.html', encoding='utf-8', newline='').read(); L = C.load(h)
    for e in L:
        if e['id'] in add:
            v = e['venue']
            e['venue'] = v[:-1] + '／' + '／'.join(add[e['id']]) + '）' if v.startswith('全国ツアー（') and v.endswith('）') else v + '／' + '／'.join(add[e['id']])
    s, end, _ = C.locate(h); x = h[:s] + C.dump(L, C.is_compact(h), '\r\n') + h[end:]
    assert '\r\r\n' not in x and x.rstrip().endswith('</html>')
    io.open('index.html', 'w', encoding='utf-8', newline='').write(x); print('書いた', len(add))
finally:
    os.remove(LK)
