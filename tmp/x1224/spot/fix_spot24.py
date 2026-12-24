# -*- coding: utf-8 -*-
# 12/24 抜き打ち 🔴 69303 ネオハレーション：12/21 21:00 発売の枠（最前確約8名）＝売り場「販売終了」「売り切れ」（係2人が別々に読んだ）→ 売り切れの印
import io, os, sys, time, subprocess
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_spot24'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    comp = C.is_compact(text)
    E = C.load(text)
    n = 0
    for e in E:
        if e['id'] == 69303:
            for t in e['tickets']:
                if t.get('startDate') == '2026-12-21' and not t.get('soldout'):
                    t['soldout'] = True; t['soldoutSince'] = '2026-12-24'; n += 1
    assert n == 1, n
    a, b, _ = C.locate(text)
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text[:a] + C.dump(E, comp, '\r\n') + text[b:])
finally:
    os.remove(LK)
r = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace')
h = io.open('index.html', encoding='utf-8', newline='').read()
print('印', n, '番人', r.returncode, r.stdout.strip()[-90:], 'CRCRLF', h.count('\r\r\n'))
