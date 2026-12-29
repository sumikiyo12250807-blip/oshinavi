# 番人が見つけた「まとめページ＋1公演ページ」の2枚を1枚に（pair33.txt で公演の番号が入っていると確かめた組・公演がこれからの分だけ）。--apply で書く
#  同じ文字で同じ締切の枠は1つに・MAP＝同じ販売と見て寄せる枠・ほかの枠は全部残す
import glob, io, json, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0, 'tools')
import compact_events as C
AP = '--apply' in sys.argv; LK = 'tmp/x1112/index.lock'
PAST = {51711, 51706, 61531, 61530, 69539}
P = [(int(a), int(b)) for a, b in re.findall(r'(?m)^## 同じ｜(\d+) ← (\d+)｜', io.open('tmp/x1229/pair33.txt', encoding='utf-8').read())]
P = [p for p in P if p[0] not in PAST]
MAP = {6299: [(0, 0)], 41595: [(0, 1)], 47950: [(0, 0)], 70412: [(0, 0)]}
watch = set()
for f in glob.glob('tools/pickup_articles.json') + glob.glob('pickup*/pickup_articles.json'): watch |= {int(x) for x in re.findall(r'(?<!\d)(\d{2,6})(?!\d)', io.open(f, encoding='utf-8').read())}
if AP:
    while True:
        try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'merge25'); os.close(fd); break
        except FileExistsError: time.sleep(5)
done, logs = [], []
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); a, z, E = C.locate(s); by = {e['id']: e for e in E}; n0 = len(E)
    for ka, kb in P:
        A, B = by[ka], by[kb]
        if kb in watch or 'new' in (A['genre'], B['genre']): print('とばす', ka, kb, '記事か新着'); continue
        before = len(A['tickets']) + len(B['tickets']); bu = B['links'].get('pia') or ''; mp = {j: i for i, j in MAP.get(kb, [])}; hit = 0; add = []; taken = set()
        for j, y in enumerate(B['tickets']):
            i = mp.get(j)
            if i is None: i = next((n for n, x in enumerate(A['tickets']) if n not in taken and (x['type'], x['date']) == (y['type'], y['date'])), None)
            if i is None: n = dict(y); n.setdefault('url', bu); add.append(n); continue
            x = A['tickets'][i]; taken.add(i); hit += 1
            assert bool(x.get('soldout')) == bool(y.get('soldout')), (ka, kb, i, j)
            if 'eventCd=' not in (x.get('url') or ''): x['url'] = y.get('url') or bu
            for k in ('startDate', 'soldoutSince'):
                if y.get(k): x[k] = min(x[k], y[k]) if x.get(k) else y[k]
        A['tickets'] += add
        for k, v in B['links'].items():
            if v and not A['links'].get(k): A['links'][k] = v
        if ka == 73014: A['artist'] = B['artist']
        if ka == 66015: A['artist'] = '江崎かれら／' + A['artist']
        A['tickets'].sort(key=lambda t: (t['date'], t['type'])); assert len(A['tickets']) == before - hit
        left = set(re.findall(r'eventCd=(\w+)', json.dumps(B))) - set(re.findall(r'eventCd=(\w+)', json.dumps(A)))
        if left: print('  番号が移らない', ka, kb, left); assert not AP
        done.append((ka, kb)); logs.append('- id%d %s → id%d に寄せた｜%s\n' % (kb, B['name'], ka, bu)); print(ka, '←', kb, A['name'][:40], '｜', A['dateLabel'][:50], '｜寄せた', hit, '足した', len(add))
        for t in A['tickets']: print('    ', t['type'], t['date'], '売切' if t.get('soldout') else '', (t.get('url') or '')[-22:])
    gone = {b for _, b in done}; E = [e for e in E if e['id'] not in gone]; assert len(E) == n0 - len(done); print('まとめる', len(done))
    if AP:
        new = s[:a] + C.dump(E, True) + s[z:]; C.check(s, new, E); io.open('index.html', 'w', encoding='utf-8', newline='').write(new)
        io.open('logs/removed_2026-12-29.md', 'a', encoding='utf-8').write('\n## 2026-12-29 同じ公演の2枚を1枚に・番人が見つけた分（枠は残っている・同じ販売は1枠に） %d件\n\n' % len(done) + ''.join(logs))
finally:
    if AP: os.remove(LK)
if AP:
    env = dict(os.environ, PYTHONIOENCODING='utf-8'); ok = True
    for c in ([sys.executable, 'tools/reconcile_pia.py', '--ids', ','.join(sorted({str(g[0]) for g in done}))], ['node', 'tools/gate_badge_render.js']):
        r = subprocess.run(c, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env); print('rc', r.returncode, r.stdout[-5000:], r.stderr[-300:]); ok &= r.returncode == 0
    print('番人', ok)
