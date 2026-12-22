# -*- coding: utf-8 -*-
# 12/22 朝 55668 REAL AKIBA BOYZ の出演者の欄が「ESPICE ／ REAL AKIBA BOYZ／ESPICE／REAL AKIBA BOYZ」の二重 → 「ESPICE／REAL AKIBA BOYZ」に（鍵の中・1か所だけ）
import io, os, time
os.chdir('C:/Users/user/oshinavi')
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix55668'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read()
    old = '{"id":55668,"artist":"ESPICE ／ REAL AKIBA BOYZ／ESPICE／REAL AKIBA BOYZ",'
    new = '{"id":55668,"artist":"ESPICE／REAL AKIBA BOYZ",'
    n = s.count(old)
    print('件数', n)
    if n == 1:
        cr = s.count('\r\r\n')
        s = s.replace(old, new)
        assert s.count('\r\r\n') == cr
        io.open('index.html', 'w', encoding='utf-8', newline='').write(s)
        print('直した')
finally:
    os.remove(LK)
