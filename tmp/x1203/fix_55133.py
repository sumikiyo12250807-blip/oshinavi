# -*- coding: utf-8 -*-
# 55133 東西狂言会：足したぴあの枠に飛び先が無い（1つの URL で作ると枠に url が付かない）→ ぴあのページを入れる（鍵の中）
import io, os, sys, time
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix55133'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read()
    E = C.load(s)
    n = 0
    for e in E:
        if e['id'] == 55133:
            for t in e['tickets']:
                if not t.get('url') and t.get('type', '').startswith('一般発売（岡山 R9年 1/7公演）'):
                    t['url'] = 'https://t.pia.jp/pia/event/event.do?eventCd=2636449'; n += 1
            print([(t.get('type'), t.get('url')) for t in e['tickets']])
    a0, a1, _ = C.locate(s)
    s2 = s[:a0] + C.dump(E, C.is_compact(s), '\r\n') + s[a1:]
    assert n == 1 and len(C.load(s2)) == len(E) and s2.count('\r\r\n') == 0
    io.open('index.html', 'w', encoding='utf-8', newline='').write(s2)
finally:
    os.remove(LK)
print('ok', n)
