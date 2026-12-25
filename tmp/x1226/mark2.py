# -*- coding: utf-8 -*-
# 66570 桂米團治×三遊亭兼好・70402 センダイガールズ＝ぴあで予定枚数終了（mark_soldout の判定）→ 印
import io, json, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
j = json.dumps(json.load(io.open('tmp/mark_soldout.json', encoding='utf-8')), ensure_ascii=False)
assert '66570' in j and '70402' in j
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'mark2'); os.close(fd); break
    except FileExistsError:
        time.sleep(3)
try:
    h = io.open('index.html', encoding='utf-8', newline='').read(); E = C.load(h); n = 0
    for e in E:
        if e['id'] in (66570, 70402):
            assert len(e['tickets']) == 1
            e['tickets'][0].update(soldout=True, soldoutSince='2026-12-26'); n += 1
    assert n == 2
    s, end, _ = C.locate(h); x = h[:s] + C.dump(E, C.is_compact(h), '\r\n') + h[end:]
    assert x.count('\r\r\n') == 0 and x.rstrip().endswith('</html>') and len(C.load(x)) == len(E)
    io.open('index.html', 'w', encoding='utf-8', newline='').write(x)
finally:
    os.remove(LK)
g = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace')
print(g.returncode, g.stdout[-170:]); assert g.returncode == 0 and '描画失敗0' in g.stdout
M = 'tmp/x1226/msg_mark2.txt'
io.open(M, 'w', encoding='utf-8').write('12/26 朝（commit だけ）：66570 桂米團治×三遊亭兼好・70402 センダイガールズ（栃木）に予定枚数終了の印（ぴあで確認）\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4BZ6XvVHwTgTg4vYVi\n')
print('commit', subprocess.run([sys.executable, '-X', 'utf8', 'tmp/x1112/commit.py', M, 'index.html', 'tmp/x1226/mark2.py'], capture_output=True).returncode)
