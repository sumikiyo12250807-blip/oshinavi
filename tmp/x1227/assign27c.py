# -*- coding: utf-8 -*-
# ① assign27.py・assign27b.py の ids_in を直す＝reconcile_pia の「🔁RETRY id=」の行（見直しの途中経過）で id を落とさない（結果の行 ✅／🚨 で決める）
# ② それで残されていた「ぴあと一致・売り切れの印つき」の新着だけを振り分ける（10:44〜10:51 の番人の結果を使う）
import io, json, os, re, sys, time
os.chdir('C:/Users/user/oshinavi')
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, 'tools')
import compact_events as C
import gate_fields as GF
OLD = "        if any(line.lstrip().startswith(m) for m in okmark):\n            continue\n"
NEW = "        if any(line.lstrip().startswith(m) for m in okmark):\n            continue\n        if line.lstrip().startswith('🔁RETRY'):\n            continue   # 🆕12/27 見直しの途中経過＝結果は次の ✅／🚨 の行（売り切れだけの UVERworld・稲葉浩志など10枚が毎日残っていた）\n"
for f in ('tmp/x1227/assign27.py', 'tmp/x1227/assign27b.py'):
    s = io.open(f, encoding='utf-8').read()
    if '見直しの途中経過' not in s:
        assert s.count(OLD) == 1, f
        s = s.replace(OLD, NEW); compile(s, f, 'exec')
        io.open(f, 'w', encoding='utf-8').write(s)
N = 'tmp/x1227/nassign27b/'
pia = io.open(N + 'pia.txt', encoding='utf-8').read()
okl = {int(m.group(1)) for m in re.finditer(r'^✅ id=(\d+)', pia, re.M)}
rty = {int(x) for x in re.findall(r'RETRY id=(\d+)', pia)}
badm = {int(x) for l in pia.splitlines() if not l.lstrip().startswith(('✅', '🔁RETRY')) for x in re.findall(r'id=(\d+)', l)}
gfb = {int(x) for l in io.open(N + 'gate_fields.txt', encoding='utf-8').read().splitlines() if not l.startswith('===') and not re.match(r'\s*R\s', l) for x in re.findall(r'(?<!\d)(\d{4,6})(?!\d)', l)}
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'assign27c'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
done = []
try:
    t = io.open('index.html', encoding='utf-8', newline='').read()
    V = set(re.findall(r'["\']?([a-z0-9_.]+)["\']?\s*:', re.search(r'GENRE_LABEL\s*=\s*\{(.*?)\}', t, re.S).group(1))) - {'new'}
    s, e_, E = C.locate(t)
    for e in E:
        if e['id'] in (okl & rty) - badm and e['id'] not in gfb and e['genre'] == 'new' and e.get('_genre') in V and not GF.artist_looks_like_title(e) \
           and (e.get('endDate') or e['date']) >= '2026-12-28' and e['tickets'] and all(k.get('soldout') for k in e['tickets']):
            e['genre'] = e['_genre']
            ex = [x for x in (e.get('_extraGenres') or []) if x != e['genre'] and x in V]
            if ex:
                e['extraGenres'] = list(dict.fromkeys(list(e.get('extraGenres') or []) + ex))
            done.append(e)
    dn = {e['id'] for e in done}
    t = t[:s] + C.dump(E, True, '\r\n') + t[e_:]
    m = re.search(r'NEW_ORDER\s*=\s*\[([^\]]*)\]', t)
    kp = [x.strip() for x in m.group(1).split(',') if x.strip() and int(x) not in dn]
    t = t[:m.start(1)] + ','.join(kp) + t[m.end(1):]
    assert t.count('\r\r\n') == 0
    if done:
        io.open('index.html', 'w', encoding='utf-8', newline='').write(t)
finally:
    os.remove(LK)
L = ['', '## 12/27 朝 3回目 売り切れの印つきのぴあの新着 %d件（reconcile_pia --ids で一致・見直しの行で残されていた分）' % len(done)]
for e in done:
    L.append('- id=%d %s → %s ／ %s' % (e['id'], (e.get('name') or '')[:50], e['genre'], (e.get('links') or {}).get('pia')))
io.open('logs/assigned_2026-12-27.md', 'a', encoding='utf-8').write('\n'.join(L) + '\n')
print('\n'.join(L), '\n新着の残り', len(kp), '見送り', sorted((okl & rty) - dn))
io.open('tmp/x1227/msg_assign27c.txt', 'w', encoding='utf-8').write(
    '12/27（commit だけ・昼の push で公開）：売り切れの印つきのぴあの新着 %d件を振り分け＝ぴあと一致しているのに reconcile_pia の「RETRY」の行で毎日残されていた・振り分けの道具も直した\n\n'
    'Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm49rD7q2gjXkwe7Vtd3\n' % len(done))
