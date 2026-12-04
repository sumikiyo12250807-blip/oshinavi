# -*- coding: utf-8 -*-
# 12/4 夜：5400 ロックンロール 12/6公演の発売前2枠（ぴあ 19:33：当日引換券 12/5 昼12:00より発売・キャンセル待ち 12/5 15:00より発売）
# fix_today04 は「11/13〜12/6公演」を 12/6公演と見まちがえて足していなかった → 「（東京 12/6公演）」で見る
import io, os, sys, time, subprocess
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
U = 'https://t.pia.jp/pia/event/event.do?eventCd=2631836'
o = io.open('tmp/x1204/fix_5400b.txt', 'w', encoding='utf-8')
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_5400b'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    E = C.load(text)
    e = [x for x in E if x['id'] == 5400][0]
    have = [t['type'] for t in e['tickets'] if '（東京 12/6公演）' in t['type']]
    if have:
        o.write('もうある %s\n' % have)
    else:
        e['tickets'][0:0] = [
            {'type': '当日引換券（東京 12/6公演）12/5 12:00発売', 'date': '2026-12-06', 'startDate': '2026-12-05', 'url': U},
            {'type': 'キャンセル待ち受付（東京 12/6公演）12/5 15:00発売', 'date': '2026-12-06', 'startDate': '2026-12-05', 'url': U},
        ]
        o.write('足した 2枠（締切は公演日 12/6）\n')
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
    io.open('tmp/x1204/msg_5400b.txt', 'w', encoding='utf-8').write(
        '12/4 夜（commit だけ）：5400 ロックンロール 12/6公演の発売前2枠を足した（当日引換券 12/5 12:00発売・キャンセル待ち 12/5 15:00発売・締切は公演日）＝fix_today04 の見まちがいの直し\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4CY8WnxaZo79rz8ENW\n')
    subprocess.run([sys.executable, 'tmp/x1112/commit.py', 'tmp/x1204/msg_5400b.txt', 'index.html', 'tmp/x1204/fix_5400b.py', 'tmp/x1204/fix_5400b.txt'])
print('ok' if ok else 'stop')
