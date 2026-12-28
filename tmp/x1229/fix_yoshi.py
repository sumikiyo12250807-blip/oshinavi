# -*- coding: utf-8 -*-
# 12/29 2:4x 吉幾三 37615 大阪 5/31 の2枠に開演時刻（e+ の実ページ LD=14:00／18:00＝tour_add28_fix.txt）＋予定表の行
import os, time
os.chdir('C:/Users/user/oshinavi')
LK = 'tmp/x1112/index.lock'
t0 = time.time()
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_yoshi'); os.close(fd); break
    except FileExistsError:
        assert time.time() - t0 < 60, '鍵がふさがっている'
        time.sleep(3)
try:
    b = open('index.html', 'rb').read()
    n = b
    old = '先着一般発売（大阪 R9年 5/31公演）2/5 10:00発売'.encode()
    for tail, hm in (('021001', '14:00'), ('021002', '18:00')):
        url = ('https://eplus.jp/sf/detail/0035730001-P0030132P' + tail).encode()
        assert n.count(url) == 1, (tail, n.count(url))
        u = n.index(url)
        a = n.rindex(b'{', 0, u)
        e = n.index(b'}', u)
        seg = n[a:e]
        assert seg.count(old) == 1, seg.decode()
        n = n[:a] + seg.replace(old, f'先着一般発売（大阪 R9年 5/31 {hm}公演）2/5 10:00発売'.encode()) + n[e:]
    assert len(n) == len(b) + 12, (len(b), len(n))
    open('index.html', 'wb').write(n)
    print('index ok', len(b), len(n))
finally:
    os.remove(LK)
p = 'plan.md'
b = open(p, 'rb').read()
nl = b'\r\n' if b'\r\n' in b[:2000] else b'\n'
first, second, rest = b.split(nl, 2)
assert '23:1x 再開'.encode() in second
line = ('- 🌙 12/29 2:37 見回り＝鎖は止まっていない・メモリの空き約9GB・新着 1024→1144（＋120＝チケットペイ4・TIGET116／松竹・宝塚・チケットボード・ラグビーは新しい公演0）'
        '・今は Bリーグ 550/914 試合（いつもの長さ・失敗0）'
        '・tour_add28＝13件に21枠を足した（FAIL の404は9枠とも終わった公演・吉幾三 37615 大阪 5/31 の2枠に 14:00／18:00 を入れた）'
        '・pair_check 100組＝同じ66・一部23・読めない7・違う4 → 5:17 に「同じ」を見る').encode()
open(p, 'wb').write(nl.join([first, second, line, rest]))
print('plan ok')
