# -*- coding: utf-8 -*-
# fix_hotel_room.py の続き：「ホールA」「TTホール」も部屋の名前として外す（部屋の言葉そのものが日本語なので、前に日本語の字を求めない）
import io, os
R = 'C:/Users/user/oshinavi/'
LOCK = R + 'tmp/x1112/index.lock'
fd = os.open(LOCK, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
os.write(fd, b'fix_hotel_room2'); os.close(fd)
try:
    raw = io.open(R + 'index.html', encoding='utf-8', newline='').read()
    old = '([^ \\u3000]*[\\u3040-\\u30ff\\u4e00-\\u9fff][^ \\u3000]*(?:ホール'
    new = '([^ \\u3000]*(?:ホール'
    assert raw.count(old) == 1, raw.count(old)
    raw = raw.replace(old, new)
    io.open(R + 'index.html', 'w', encoding='utf-8', newline='').write(raw)
    print('書いた')
finally:
    os.remove(LOCK)
