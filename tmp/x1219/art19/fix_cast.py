# -*- coding: utf-8 -*-
# 12/19 記事の独立FC：サンパチライブ（67264）の出演を売り場（FANY・ぴあ）の8組に（COWCOW・テンダラー・吉田たちが抜けていた）
#   並びは売り場の表記どおり。鍵の中でほかの道具は呼ばない。
import os, sys, time
os.chdir('C:/Users/user/oshinavi')
LOCK = 'tmp/x1112/index.lock'
OLD = '{"id":67264,"artist":"タカアンドトシ／モンスターエンジン／トット／ミキ／ダイタク",'.encode()
NEW = '{"id":67264,"artist":"COWCOW／テンダラー／タカアンドトシ／モンスターエンジン／トット／吉田たち／ダイタク／ミキ",'.encode()
t0 = time.time()
while True:
    try:
        fd = os.open(LOCK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_cast_1219'); os.close(fd); break
    except FileExistsError:
        if time.time() - t0 > 1800:
            print('鍵が30分あかない'); sys.exit(2)
        time.sleep(5)
try:
    b = open('index.html', 'rb').read()
    if b.count(OLD) != 1:
        print('見つからない', b.count(OLD)); sys.exit(1)
    open('index.html', 'wb').write(b.replace(OLD, NEW))
    print('直した 67264')
finally:
    os.remove(LOCK)
