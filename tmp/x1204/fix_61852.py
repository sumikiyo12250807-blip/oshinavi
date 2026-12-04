# -*- coding: utf-8 -*-
# 12/4 夜：61852 C.I.A. 動画配信＝ぴあの一般発売は1行（受付中 ～2026/12/27 20:00）。古い名前の枠を外し、残す枠に締切を入れる
import io, os, sys, time, subprocess
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
OLD = '一般発売（全国 12/12〜12/27公演）12/4 18:00発売'
NEW = '一般発売【動画配信】（全国 12/12〜12/27公演）12/4 18:00発売'
o = io.open('tmp/x1204/fix_61852.txt', 'w', encoding='utf-8')
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_61852'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    E = C.load(text)
    e = [x for x in E if x['id'] == 61852][0]
    ts = [t['type'] for t in e['tickets']]
    assert ts.count(OLD) == 1 and ts.count(NEW) == 1 and len(ts) == 2, ts
    e['tickets'] = [t for t in e['tickets'] if t['type'] != OLD]
    t = e['tickets'][0]
    t['type'] = '一般発売【動画配信】（全国 12/12〜12/27公演）〜12/27 20:00'
    t['date'] = '2026-12-27'
    o.write('外した %s\n締切を入れた %s\n' % (OLD, t['type']))
    s, end, _ = C.locate(text)
    text = text[:s] + C.dump(E, C.is_compact(text), '\r\n') + text[end:]
    assert text.count('\r\r\n') == 0
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
r = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace')
o.write(r.stdout[-300:] + '\n')
ok = '描画失敗0' in r.stdout
o.write('ok=%s\n' % ok)
o.close()
if ok:
    io.open('tmp/x1204/msg_61852.txt', 'w', encoding='utf-8').write(
        '12/4 夜（commit だけ）：61852 C.I.A. 動画配信＝ぴあの一般発売1行どおりに（古い名前の枠を外し、〜12/27 20:00 の締切を入れた）・描画失敗0\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4CY8WnxaZo79rz8ENW\n')
    subprocess.run([sys.executable, 'tmp/x1112/commit.py', 'tmp/x1204/msg_61852.txt', 'index.html', 'tmp/x1204/fix_61852.py', 'tmp/x1204/fix_61852.txt', 'tmp/x1204/peek_61852.py', 'tmp/x1204/peek_61852.txt', 'tmp/x1204/fix_today04.py', 'tmp/x1204/wait_heal.py'])
print('ok' if ok else 'stop')
