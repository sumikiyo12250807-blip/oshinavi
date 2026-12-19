# -*- coding: utf-8 -*-
# 12/19 記事の独立FC：グレン・ミラーの全国ツアーのカード 46162 の会場の並びに 盛岡市民文化ホール 大ホール（岩手 4/25）が無い
#   （枠は heal で岩手のプレリザーブが入った）→ 並びの最後に足す
import io, os, sys, time
os.chdir('C:/Users/user/oshinavi')
LOCK = 'tmp/x1112/index.lock'
OLD = '／iichiko グランシアタ）","prefecture"'
NEW = '／iichiko グランシアタ／盛岡市民文化ホール 大ホール）","prefecture"'
t0 = time.time()
while True:
    try:
        fd = os.open(LOCK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_glenn_1219'); os.close(fd); break
    except FileExistsError:
        if time.time() - t0 > 1800:
            print('鍵が30分あかない'); sys.exit(2)
        time.sleep(5)
try:
    b = io.open('index.html', encoding='utf-8', newline='').read()
    i = b.index('{"id":46162,')
    j = b.index('\n', i)
    line = b[i:j]
    if line.count(OLD) != 1:
        print('見つからない', line.count(OLD)); sys.exit(1)
    b = b[:i] + line.replace(OLD, NEW) + b[j:]
    io.open('index.html', 'w', encoding='utf-8', newline='').write(b)
    print('足した 46162 盛岡')
finally:
    os.remove(LOCK)
