# -*- coding: utf-8 -*-
# 12/10 夜通しの最後：県が空のカード＝同じ会場名から写す → 枠の括弧に県 → 画面の番人 → commit（明朝の新着の番人の前）
import io, os, sys, time, subprocess
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
LK = 'tmp/x1112/index.lock'
out = io.open('tmp/x1229/pref29n.txt', 'a', encoding='utf-8')
def log(s):
    out.write(time.strftime('%H:%M:%S ') + s + '\n'); out.flush()
def run(cmd, node=False):
    c = subprocess.run(([] if node else [sys.executable]) + cmd, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    log('=== %s rc %d %s' % (' '.join(cmd)[:80], c.returncode, c.stdout.strip()[-300:]))
    return c
# 🚨11/26 直した：pref_from_venue は自分で鍵を取る＝鍵を持ったまま呼ぶと自分を待って止まる（11/26 朝 25分止まった）
run(['tmp/x1113/pref_from_venue.py', '--apply'])
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'pref29n'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
try:
    run(['tools/fill_slot_pref.py', '--apply'])   # fill_slot_pref は鍵を取らない＝ここで持つ
finally:
    os.remove(LK)
h = io.open('index.html', encoding='utf-8', newline='').read()
log('CRCRLF %d' % h.count('\r\r\n'))
r = run(['node', 'tools/gate_badge_render.js'], node=True)
if r.returncode == 0 and h.count('\r\r\n') == 0:
    io.open('tmp/x1229/msg_pref29n.txt', 'w', encoding='utf-8').write(
        '12/29 夜通し（commit だけ）：今夜入った分の県が空のカード＝同じ会場名の他のカードの県を写す（pref_from_venue）・枠の括弧に県（fill_slot_pref）\n\n'
        'Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4A3QKjwD29cH32GgWb\n')
    run(['tmp/x1112/commit.py', 'tmp/x1229/msg_pref29n.txt', 'index.html'])
log('おわり')
