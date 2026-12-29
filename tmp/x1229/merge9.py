# 同じ公演の2枚を1枚に・残り9組（公演の番号が同じと確かめた組）。同じ販売は1枠に、時期の違う先行は両方残す。--apply で書く
import glob, io, json, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0, 'tools')
import compact_events as C
AP = '--apply' in sys.argv; LK = 'tmp/x1112/index.lock'
# (残す, 寄せる, 同じ販売の組＝[(残す側の枠番号, 寄せる側の枠番号)])
G = [(66938, 4089, []), (21695, 4689, [(0, 0), (1, 1), (2, 2)]), (66031, 5069, [(0, 0)]), (66028, 5421, [(0, 0)]), (51215, 10724, []), (72912, 29311, []), (69564, 30924, [(0, 0)]), (45940, 33834, []), (66652, 61426, [(0, 0)])]
watch = set()
for f in glob.glob('tools/pickup_articles.json') + glob.glob('pickup*/pickup_articles.json'): watch |= {int(x) for x in re.findall(r'(?<!\d)(\d{2,6})(?!\d)', io.open(f, encoding='utf-8').read())}
if AP:
    while True:
        try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'merge9'); os.close(fd); break
        except FileExistsError: time.sleep(5)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); a, z, E = C.locate(s); by = {e['id']: e for e in E}; n0 = len(E); logs = []
    for ka, kb, same in G:
        A, B = by[ka], by[kb]; assert kb not in watch, ('記事につながる', kb); assert 'new' not in (A['genre'], B['genre'])
        before = len(A['tickets']) + len(B['tickets']); used = set(); bu = B['links'].get('pia') or ''
        for i, j in same:
            x, y = A['tickets'][i], B['tickets'][j]; used.add(j)
            assert bool(x.get('soldout')) == bool(y.get('soldout')) and re.search(r'（.*?公演）', x['type'])[0] == re.search(r'（.*?公演）', y['type'])[0], (ka, i, j)
            if not x.get('url'): x['url'] = y.get('url') or bu
            for k in ('startDate', 'soldoutSince'):
                if y.get(k): x[k] = min(x[k], y[k]) if x.get(k) else y[k]
        for j, y in enumerate(B['tickets']):
            if j not in used: n = dict(y); n.setdefault('url', bu); A['tickets'].append(n)
        for k, v in B['links'].items():
            if v and not A['links'].get(k): A['links'][k] = v
        if ka == 21695: A['artist'] = B['artist']
        if ka == 51215: A['name'] = B['name']
        A['tickets'].sort(key=lambda t: (t['date'], t['type'])); assert len(A['tickets']) == before - len(same)
        left = set(re.findall(r'eventCd=(\w+)', json.dumps(B))) - set(re.findall(r'eventCd=(\w+)', json.dumps(A))); assert not left, (kb, left)
        logs.append('- id%d %s → id%d に寄せた｜%s\n' % (kb, B['name'], ka, bu)); print(ka, '←', kb, A['name']); [print('    ', t) for t in A['tickets']]
    gone = {g[1] for g in G}; E = [e for e in E if e['id'] not in gone]; assert len(E) == n0 - 9
    if AP:
        new = s[:a] + C.dump(E, True) + s[z:]; C.check(s, new, E); io.open('index.html', 'w', encoding='utf-8', newline='').write(new)
        io.open('logs/removed_2026-12-29.md', 'a', encoding='utf-8').write('\n## 2026-12-29 同じ公演の2枚を1枚に・残り9組（枠は残っている・同じ販売は1枠に） 9件\n\n' + ''.join(logs))
finally:
    if AP: os.remove(LK)
if AP:
    env = dict(os.environ, PYTHONIOENCODING='utf-8'); ok = True
    for c in ([sys.executable, 'tools/reconcile_pia.py', '--ids', ','.join(str(g[0]) for g in G)], ['node', 'tools/gate_badge_render.js']):
        r = subprocess.run(c, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env); print('rc', r.returncode, r.stdout[-1500:], r.stderr[-300:]); ok &= r.returncode == 0
    print('番人', ok)
