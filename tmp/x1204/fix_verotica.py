# -*- coding: utf-8 -*-
# 12/4 夜：「べロティカ」（ひらがなの べ）→「ベロティカ」（公演名・公式どおりカタカナ）を鍵の中で全部
import io, os, time, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
LK = 'tmp/x1112/index.lock'
out = io.open('tmp/x1204/fix_verotica.txt', 'w', encoding='utf-8')
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_verotica1204'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    h = io.open('index.html', encoding='utf-8', newline='').read()
    n = h.count('べロティカ')
    crlf0 = h.count('\r\r\n')
    h2 = h.replace('べロティカ', 'ベロティカ')
    assert len(h2) == len(h) and h2.count('\r\r\n') == crlf0 == 0
    io.open('index.html', 'w', encoding='utf-8', newline='').write(h2)
    out.write('直した %d か所\n' % n)
finally:
    os.remove(LK)
r = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace')
out.write(r.stdout[-400:] + '\n')
ok = '描画失敗0' in r.stdout
out.write('ok=%s\n' % ok)
if ok:
    io.open('tmp/x1204/msg_verotica.txt', 'w', encoding='utf-8').write(
        '12/4 夜（commit だけ）：アーティスト名「べロティカ」（ひらがなの べ）を公演名どおり「ベロティカ」に（カード 61648 ほか・描画失敗0）\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4CY8WnxaZo79rz8ENW\n')
    r = subprocess.run([sys.executable, 'tmp/x1112/commit.py', 'tmp/x1204/msg_verotica.txt', 'index.html', 'tmp/x1204/fix_verotica.py', 'tmp/x1204/fix_verotica.txt'], capture_output=True, text=True, encoding='utf-8', errors='replace')
    out.write(r.stdout[-300:] + r.stderr[-300:])
out.close()
