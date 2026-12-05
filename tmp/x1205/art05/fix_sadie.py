# -*- coding: utf-8 -*-
# 55319 Sadie のカードの名前を公式のツアー名に（記事の係と FC の係が公式サイトで確かめた＝https://sadierevival.com/news/30916）
import io, os, sys, time, subprocess, atexit
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_sadie'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
atexit.register(lambda: os.path.exists(LK) and os.remove(LK))
o = io.open('tmp/x1205/art05/fix_sadie.txt', 'w', encoding='utf-8')
t = io.open('index.html', encoding='utf-8', newline='').read()
s, end, E = C.locate(t)
n = 0
for e in E:
    if e['id'] == 55319 and e.get('name') == 'Sadie':
        e['name'] = 'Sadie TOUR 2027 THE BLEEDING BLACK MASS'
        n += 1
o.write('直した %d\n' % n)
assert n == 1
t2 = t[:s] + C.dump(E, C.is_compact(t)) + t[end:]
assert '\r\r\n' not in t2
io.open('index.html', 'w', encoding='utf-8', newline='').write(t2)
os.remove(LK)
r = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace')
o.write('render rc=%d %s\n' % (r.returncode, r.stdout[-300:]))
if '描画失敗0' in r.stdout:
    io.open('tmp/x1205/art05/msg_sadie.txt', 'w', encoding='utf-8').write(
        '12/5 昼（commit だけ・夜の push に乗る）：55319 Sadie のカードの名前を公式のツアー名「Sadie TOUR 2027 THE BLEEDING BLACK MASS」に（記事の下調べと独立の確かめで公式サイトを見た）・描画失敗0\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4CY8WnxaZo79rz8ENW\n')
    c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', 'tmp/x1205/art05/msg_sadie.txt', 'index.html'], capture_output=True, text=True, encoding='utf-8', errors='replace')
    o.write('commit rc=%d\n' % c.returncode)
o.close()
