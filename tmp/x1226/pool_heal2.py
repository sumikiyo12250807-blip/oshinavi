# -*- coding: utf-8 -*-
# 12/26 昼前：朝の振り分けで番人に出た新着の TIGET・チケットダイブを売り場の今の状態に作り直す（鍵の中）
#  → 画面の番人 → commit → 直した分だけ assign26 の写しで番人を通して振り分け。ログ tmp/x1226/pool_heal2.txt
import io, json, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
env = dict(os.environ, PYTHONIOENCODING='utf-8'); D = 'tmp/x1226/'; LK = 'tmp/x1112/index.lock'
log = io.open(D + 'pool_heal2.txt', 'w', encoding='utf-8')
def W(m):
    log.write(time.strftime('%H:%M:%S ') + str(m) + '\n'); log.flush()
def run(a):
    r = subprocess.run(a if a[0] == 'node' else [sys.executable, '-X', 'utf8'] + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    W('=== %s rc=%d\n%s\n%s' % (' '.join(a)[:90], r.returncode, r.stdout.strip()[-2500:], r.stderr.strip()[-600:]))
    return r
read = lambda: io.open('index.html', encoding='utf-8', newline='').read()
rep = {k: set(map(int, re.findall(r'id[=\s]?(\d{4,6})', io.open('tmp/gate_%s_report.txt' % k, encoding='utf-8').read()))) for k in ('tiget', 'ticketdive')}
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'pool_heal2'); os.close(fd); break
    except FileExistsError:
        time.sleep(5)
try:
    h = read(); old = {e['id']: e for e in C.load(h)}
    ids = {k: sorted(i for i in v if i in old and old[i]['genre'] == 'new') for k, v in rep.items()}
    W({k: len(v) for k, v in ids.items()})
    for k in ids:
        if ids[k]:
            run(['tools/heal_%s.py' % k, '--ids', ','.join(map(str, ids[k])), '--apply'])
    x = read(); new = {e['id']: e for e in C.load(x)}
    mine = set(ids['tiget'] + ids['ticketdive'])
    other = [i for i in old if new.get(i) != old[i] and i not in mine]
    gone = [i for i in mine if i in new and old[i].get('tickets') and not new[i].get('tickets')]
    g = run(['node', 'tools/gate_badge_render.js'])
    ok = not other and not gone and len(new) == len(old) and '\r\r\n' not in x and g.returncode == 0 and '描画失敗0' in g.stdout
    W('ほかが変わった %s ／ 枠が空になった %s ／ 直った %d ／ %s' % (other[:9], gone, sum(new.get(i) != old[i] for i in mine), 'OK' if ok else '🚨 戻した'))
    if not ok:
        io.open('index.html', 'w', encoding='utf-8', newline='').write(h)
finally:
    os.remove(LK)
if ok:
    io.open(D + 'msg_heal2.txt', 'w', encoding='utf-8').write('12/26（commit だけ・昼の push で公開）：番人に出た新着の TIGET・チケットダイブを売り場の今の状態に作り直した（heal_tiget／heal_ticketdive）\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4BZ6XvVHwTgTg4vYVi\n')
    run(['tmp/x1112/commit.py', D + 'msg_heal2.txt', 'index.html', D + 'pool_heal2.py'])
    s = io.open(D + 'assign26.py', encoding='utf-8').read()
    for a, b in (("D = 'tmp/x1226/nassign26/'", "D = 'tmp/x1226/nassign26b/'"), ("b'assign26_other'", "b'assign26b_other'"), ("b'assign26')", "b'assign26b')"),
                 ("（夜通しの ぴあ発売前 101・ぴあ発売中 ほか）", "（TIGET・チケットダイブを作り直した分）"), ("## 12/26 朝 新着", "## 12/26 昼前 新着"),
                 ("    cand[v].append(e['id'])\nL('候補", "    if e['id'] in _MINE:\n        cand[v].append(e['id'])\nL('候補")):
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    s = s.replace("env = dict(", "_MINE = set(%s)\nenv = dict(" % sorted(mine), 1)
    io.open(D + 'assign26b.py', 'w', encoding='utf-8').write(s)
    run([D + 'assign26b.py'])
W('おわり')
