# -*- coding: utf-8 -*-
# 12/19 宿ボタンの2行目が実物で「…」に切れた＝字を 4.6→4.0cqw・文字の右端を 27%→24% に
import os, sys, time
os.chdir('C:/Users/user/oshinavi')
LOCK = 'tmp/x1112/index.lock'
EDITS = [(b'.hw-txt .hw-1{font-size:4.1cqw;color:#ffe46a}.hw-txt .hw-2{font-size:4.6cqw}',
          b'.hw-txt .hw-1{font-size:4.1cqw;color:#ffe46a}.hw-txt .hw-2{font-size:4.0cqw}'),
         (b'.hw-txt .hw-t{position:absolute;left:5%;right:27%;', b'.hw-txt .hw-t{position:absolute;left:5%;right:24%;')]
t0 = time.time()
while True:
    try:
        fd = os.open(LOCK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'hotel_btn_1219b'); os.close(fd); break
    except FileExistsError:
        if time.time() - t0 > 1800:
            print('鍵が30分あかない'); sys.exit(2)
        time.sleep(5)
try:
    b = open('index.html', 'rb').read()
    for old, new in EDITS:
        if b.count(old) != 1:
            print('見つからない', old[:50]); sys.exit(1)
        b = b.replace(old, new)
    open('index.html', 'wb').write(b)
    print('直した')
finally:
    os.remove(LOCK)
p = 'tools/build_artist_pages.py'
s = open(p, encoding='utf-8').read()
s = s.replace('.hw-txt .hw-2{font-size:4.6cqw}', '.hw-txt .hw-2{font-size:4.0cqw}').replace(
    '.hw-txt .hw-t{position:absolute;left:5%;right:27%;', '.hw-txt .hw-t{position:absolute;left:5%;right:24%;')
open(p, 'w', encoding='utf-8').write(s)
print('アーティストの道具も')
