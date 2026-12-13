# -*- coding: utf-8 -*-
# 12/13 抜き打ち 31897 海宝直人 12/20 13:00 の枠名＝売り切れの時の「11/25 11:00発売」→ e+ の締切「〜12/16 18:00」
import io, os, sys, time
R = 'C:/Users/user/oshinavi/'
os.chdir(R)
sys.path.insert(0, R + 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'spot1213_fix2'); os.close(fd); break
    except FileExistsError:
        time.sleep(5)
try:
    src = io.open('index.html', encoding='utf-8', newline='').read()
    s0, end, E = C.locate(src)
    n = 0
    for e in E:
        if e['id'] == 31897:
            for t in e['tickets']:
                if t.get('url', '').endswith('P0030005P021003') and t['type'] == '先着一般発売（東京 12/20 13:00公演）11/25 11:00発売':
                    t['type'] = '先着一般発売（東京 12/20 13:00公演）〜12/16 18:00'; n += 1
    out = src[:s0] + C.dump(E, C.is_compact(src), '\r\n') + src[end:]
    assert out.count('\r\r\n') == 0
    io.open('index.html', 'w', encoding='utf-8', newline='').write(out)
    print('直した', n)
finally:
    os.remove(LK)
