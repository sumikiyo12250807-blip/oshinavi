# -*- coding: utf-8 -*-
# 66992 ホロライブと映画館にアッセンブル!＝一般の先着の受付は 12/18 10:00〜12/20 16:00（ホロライブ公式のニュース 20261211-02-89）
#  カードは「12/18 10:00発売」で締切なし＝締切を入れる（鍵の中）→ 画面の番人 → commit
import io, os, sys, time, subprocess
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix66992'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
n = 0
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    E = C.load(text)
    for e in E:
        if e['id'] == 66992:
            for t in e['tickets']:
                if t['type'] == '一般発売（北海道・東京・愛知・大阪・福岡 12/21公演）12/18 10:00発売':
                    t['type'] += '〜12/20 16:00'; t['date'] = '2026-12-20'
                    t.setdefault('url', e['links'].get('pia')); n += 1
            print(e['tickets'])
    s, end, _ = C.locate(text)
    text = text[:s] + C.dump(E, C.is_compact(text), '\r\n') + text[end:]
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
r = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace')
ok = n == 1 and '描画失敗0' in r.stdout and io.open('index.html', encoding='utf-8', newline='').read().count('\r\r\n') == 0
print('直した', n, '番人', ok)
if ok:
    io.open('tmp/x1217/x/msg_66992.txt', 'w', encoding='utf-8').write(
        '12/17（commit だけ）：66992 ホロライブと映画館にアッセンブル! の一般の先着に締切 〜12/20 16:00（ホロライブ公式のニュース）＝X の主役の下調べで見つけた\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4CZkkEtgxyNX1PUCG3\n')
    c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', 'tmp/x1217/x/msg_66992.txt', 'index.html', 'tmp/x1217/x/fix_66992.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
    print('commit rc', c.returncode)
