# -*- coding: utf-8 -*-
# 12/26 朝 CoRich の19件＝番人の M（出演者の欄）・R（fes の札）の知らせだけで外れていた → 入れ直す（楽天の put_rk26.py と同じわけ）
#  写し元の道具 tmp/x1225/corich25.py も同じ所を直す → 番人 → commit
import io, json, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
env = dict(os.environ, PYTHONIOENCODING='utf-8'); LK = 'tmp/x1112/index.lock'
S, D = 'tmp/x1225/corich_n/', 'tmp/x1226/'
def run(a):
    r = subprocess.run((['node'] if a[0].endswith('.js') else [sys.executable]) + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    return r.returncode, r.stdout + '\n' + r.stderr
def rd():
    return io.open('index.html', encoding='utf-8', newline='').read()
p = 'tmp/x1225/corich25.py'
s = io.open(p, encoding='utf-8', newline='').read()
a = "re.findall(r'\\bid(\\d+)\\b', t1)}"
if a in s:
    assert s.count(a) == 1
    s = s.replace(a, "re.findall(r'\\bid(\\d+)\\b', '\\n'.join(x for x in t1.splitlines() if not re.match(r'\\s*[MR] id\\d+ ', x)))}")
    compile(s, p, 'exec'); io.open(p, 'w', encoding='utf-8', newline='').write(s)
names = {x[1] for x in json.load(io.open(S + 'corich_go_result.json', encoding='utf-8'))['removed']}
B = json.load(io.open(S + 'corich_built_full.json', encoding='utf-8'))
B['entries'] = [e for e in B['entries'] if e['name'] in names]
print('外れていた題', len(names), '組み上がりから拾えた', len(B['entries']))
json.dump(B, io.open(D + 'corich_put26.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'put_corich26'); os.close(fd); break
    except FileExistsError:
        time.sleep(5)
try:
    before = {e['id'] for e in C.load(rd())}
    for c in (['tools/inject_corich.py', D + 'corich_put26.json', '--apply', '--same-name-ok', '--report', D + 'corich_put26.txt', '--buttons', D + 'corich_put26_btn.json'],
              ['tools/compact_events.py', '--apply']):
        rc, t = run(c); print(c[0], rc, t[-400:]); assert rc == 0
finally:
    os.remove(LK)
h = rd(); E = C.load(h)
new = [e for e in E if e['id'] not in before]
ids = {e['id'] for e in new}
for e in new:
    print(e['id'], '｜', e['name'], '｜', e['artist'], '｜', e['date'], '｜', e['prefecture'], '｜', e['tickets'][0]['type'])
rc, t = run(['tools/gate_fields.py'])
hit = [x for x in t.splitlines() if any('id%d ' % i in x for i in ids)]
hard = [x for x in hit if not re.match(r'\s*[MR] id\d+ ', x)]
print('gate_fields 新しい分', len(hit), 'そのうち直しが要る', len(hard), hard)
rc, t = run(['tools/gate_badge_render.js']); ok = rc == 0 and '描画失敗0' in t
print('画面の番人', rc, t[-200:])
no = re.findall(r'\d+', re.search(r'NEW_ORDER\s*=\s*\[([^\]]*)\]', h).group(1))
pool = sum(e['genre'] == 'new' for e in E)
print('カード', len(E), '新着', pool, 'NEW_ORDER', len(no), 'CRCRLF', h.count('\r\r\n'), h.rstrip().endswith('</html>'))
if hard or not ok or pool != len(no):
    print('🚨 commit しない'); sys.exit(1)
M = D + 'msg_corich26.txt'
io.open(M, 'w', encoding='utf-8').write(
    '12/26 朝（commit だけ）：CoRich の%d件を新着へ入れ直し（出演者の欄・fes の札の知らせだけで外れていた）・道具 corich25.py を直した・朝の道具を今日の日付に\n\n'
    'Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4BZ6XvVHwTgTg4vYVi\n' % len(new))
rc, t = run(['tmp/x1112/commit.py', M, 'index.html', p, D + 'put_corich26.py', D + 'corich_put26.json', D + 'mk_morning26.py'])
print('commit', rc)
print(subprocess.run(['git', 'show', '--stat', '--format=%h %ad', 'HEAD'], capture_output=True, text=True, encoding='utf-8').stdout[-500:])
