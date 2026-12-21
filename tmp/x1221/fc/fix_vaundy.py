# -*- coding: utf-8 -*-
# 12/21 Vaundy 70176：公演は 2028 年（R10年）なのに枠の括弧が「（東京 2/11〜2/12公演）」＝年が抜けて今年のように読める → R10年 を付ける（鍵の中）
import io, os, sys, time
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_vaundy'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    E = C.load(text)
    n = 0
    for e in E:
        if e['id'] == 70176:
            for t in e['tickets']:
                if '（東京 2/11〜2/12公演）' in t['type']:
                    t['type'] = t['type'].replace('（東京 2/11〜2/12公演）', '（東京 R10年 2/11〜2/12公演）'); n += 1
                    print(t['type'])
    assert n == 1
    s, end, _ = C.locate(text)
    text = text[:s] + C.dump(E, C.is_compact(text), '\r\n') + text[end:]
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
