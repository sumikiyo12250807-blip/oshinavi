# -*- coding: utf-8 -*-
# 12/17 記事の書き手が見つけた穴：将棋 67738（第85期A級順位戦最終局 静岡）にぴあの受付ページ w.pia.jp/t/shougikai/ が無い＝links.pia に足す（枠は触らない）→ 番人 → commit
import io, os, sys, time, subprocess, json
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
U = 'https://w.pia.jp/t/shougikai/'
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_shogi'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    E = C.load(text)
    e = next(x for x in E if x['id'] == 67738)
    print(json.dumps({'links': e.get('links'), 'tickets': [(t.get('type'), t.get('url')) for t in e['tickets']]}, ensure_ascii=False))
    L = e.setdefault('links', {})
    if not L.get('pia'):
        L['pia'] = U
    s, end, _ = C.locate(text)
    text = text[:s] + C.dump(E, C.is_compact(text), '\r\n') + text[end:]
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
r1 = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace')
h = io.open('index.html', encoding='utf-8', newline='').read()
ok = r1.returncode == 0 and '描画失敗0' in r1.stdout and h.count('\r\r\n') == 0
print('番人', ok)
if ok:
    io.open('tmp/x1217/msg_shogi.txt', 'w', encoding='utf-8').write('12/17 昼（commit だけ）：将棋 67738 第85期A級順位戦最終局 静岡にぴあの受付ページ（w.pia.jp/t/shougikai/）のリンクを足した（記事の書き手が見つけた）\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4CZkkEtgxyNX1PUCG3\n')
    c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', 'tmp/x1217/msg_shogi.txt', 'index.html', 'tmp/x1217/fix_shogi.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
    print('commit', c.returncode)
