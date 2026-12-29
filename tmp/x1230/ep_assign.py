# -*- coding: utf-8 -*-
# e+ の新着：照合で枠に食い違いがないのに「出演欄の名前が足りない」お知らせの行の番号まで止めていた分を振り分ける＋振り分けの道具の穴をふさぐ
import io, json, os, re, subprocess, sys, time, unicodedata
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0, 'tools')
import compact_events as C, gate_fields as GF
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1230/'; LK = 'tmp/x1112/index.lock'
o = io.open(D + 'nassign30/eplus.txt', encoding='utf-8').read()
i, j = o.index('🟠CAST'), o.index('🚨 FAIL')
cast, rest = o[i:j], o[:i] + o[j:]
ci = {int(x) for x in re.findall(r'(?m)^  id(\d+) ', cast)}
bad = {int(x) for x in re.findall(r'(?<![A-Za-z])id[=\s]?(\d{4,6})', rest)}
go = ci - bad
p = D + 'assign30.py'
s = io.open(p, encoding='utf-8').read()
a = "    bad['eplus'] = ids_in(o)\n"
b = "    o = re.sub(r'(?ms)^🟠CAST.*?(?=^🚨 FAIL|^===|\\Z)', '', o)   # 🆕12/30 出演欄のお知らせは枠の食い違いではない（29枚が毎日残っていた）\n" + a
if b not in s:
    assert s.count(a) == 1
    io.open(p, 'w', encoding='utf-8').write(s.replace(a, b))
g = subprocess.run([sys.executable, 'tools/gate_fields.py'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env).stdout
gb = {int(x) for l in g.splitlines() if not l.startswith('===') and not re.match(r'\s*R\s', l) for x in re.findall(r'(?<!\d)(\d{4,6})(?!\d)', l)}
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'ep_assign'); os.close(fd); break
    except FileExistsError:
        time.sleep(3)
try:
    t = io.open('index.html', encoding='utf-8', newline='').read()
    V = set(re.findall(r'["\']?([a-z0-9_.]+)["\']?\s*:', re.search(r'GENRE_LABEL\s*=\s*\{(.*?)\}', t, re.S).group(1))) - {'new'}
    x, z, E = C.locate(t)
    done = []
    for e in E:
        if e['id'] in go and e['id'] not in gb and e.get('genre') == 'new' and e.get('_genre') in V and not GF.artist_looks_like_title(e):
            e['genre'] = e['_genre']
            ex = [q for q in (e.get('_extraGenres') or []) if q != e['genre'] and q in V]
            if GF.FES_NAME.search(unicodedata.normalize('NFKC', e.get('name') or '')) and e['genre'] != 'fes':
                ex.append('fes')
            if ex:
                e['extraGenres'] = list(dict.fromkeys(list(e.get('extraGenres') or []) + ex))
            done.append(e)
    out = t[:x] + C.dump(E, True, '\r\n') + t[z:]
    dn = {str(e['id']) for e in done}
    mo = re.search(r'NEW_ORDER\s*=\s*\[([^\]]*)\]', out)
    kp = [q.strip() for q in mo.group(1).split(',') if q.strip() and q.strip() not in dn]
    out = out[:mo.start(1)] + ','.join(kp) + out[mo.end(1):]
    assert C.load(out) == E
    io.open('index.html', 'w', encoding='utf-8', newline='').write(out)
finally:
    os.remove(LK)
print('お知らせだけ', len(go), '食い違い', sorted(bad), '振り分けた', len(done), '新着の残り', len(kp))
L = ['', '## 12/30 朝 イープラスの新着の振り分けの追加 %d件（枠の照合は食い違いなし・出演欄のお知らせだけで止まっていた分）' % len(done)]
for e in done:
    u = next((q.get('url') for q in e['tickets'] if q.get('url')), '')
    L.append('- id=%s %s → %s ／ %s' % (e['id'], (e.get('name') or '')[:50].replace('\n', ' '), '＋'.join([e['genre']] + (e.get('extraGenres') or [])), u))
    print(L[-1][:110])
io.open('logs/assigned_2026-12-30.md', 'a', encoding='utf-8').write('\n'.join(L) + '\n')
r = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace')
print('画面の番人', r.returncode, r.stdout.strip()[-200:])
h = subprocess.run([sys.executable, 'tmp/heal_head_compare_1805.py'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
print('HEAD比べ', h.stdout.strip()[-500:])
