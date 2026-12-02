# -*- coding: utf-8 -*-
# 昼の番人 gate_today_started が鳴った2枠（ぴあの生のページで確かめた）
#  5400 ロックンロール：当日引換券＜12/3公演＞＝「予定枚数終了」→ 売り切れの印
#  61389 喜楽館 4月：「一般発売（…）12/2 12:00発売」は、同じ受付の「一般発売【朝席・夜席】（…）〜4/17 23:59」が既にある＝古い発売前の枠を外す
import io, os, sys, time
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_today2'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    s, end, E = C.locate(text)
    by = {e['id']: e for e in E}
    n = 0
    for t in by[5400]['tickets']:
        if t.get('type') == '当日引換券（東京 12/3公演）12/2 12:00発売' and not t.get('soldout'):
            t['soldout'] = True
            t['soldoutSince'] = '2026-12-02'
            n += 1
    k = by[61389]['tickets']
    assert any('〜4/17 23:59' in (t.get('type') or '') for t in k)
    before = len(k)
    by[61389]['tickets'] = [t for t in k if t.get('type') != '一般発売（兵庫 R9年 4/18公演）12/2 12:00発売']
    n += before - len(by[61389]['tickets'])
    assert n == 2, n
    nl = '\r\n' if '\r\n' in text[:s] else '\n'
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text[:s] + C.dump(E, True, nl) + text[end:])
    print('直した', n)
finally:
    os.remove(LK)
