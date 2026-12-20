# -*- coding: utf-8 -*-
# 12/20 昼に残した枠の直し
#  61380 オペラ座の怪人 名古屋：ぴあの今の一般発売は「8/1〜8/8公演 〜8/6 23:59」＝古い「8/1〜8/7公演 12/20 10:00発売」は同じ受付の古い形なので外す
#  68534 バーミンガム市響：ぴあのまとめページで東京 6/29 の一般発売は予定枚数終了（係の読み・heal の sold が一致）＝売り切れの印
import io, os, sys, time
R = 'C:/Users/user/oshinavi/'
sys.path.insert(0, R + 'tools')
import compact_events as C
LK = R + 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix3_1220'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
log = []
try:
    p = R + 'index.html'
    text = io.open(p, encoding='utf-8', newline='').read()
    s, end, E = C.locate(text)
    by = {e['id']: e for e in E}
    e = by[61380]
    old = '一般発売（愛知 R9年 8/1〜8/7公演）12/20 10:00発売'
    assert any(t['type'] == '一般発売（愛知 R9年 8/1〜8/8公演）〜8/6 23:59' for t in e['tickets'])
    n0 = len(e['tickets'])
    e['tickets'] = [t for t in e['tickets'] if t['type'] != old]
    log.append('61380 古い一般発売の枠を外した %d→%d' % (n0, len(e['tickets'])))
    for t in by[68534]['tickets']:
        if t['type'] == '一般発売（東京 R9年 6/29公演）12/20 10:00発売':
            t['soldout'] = True; t['soldoutSince'] = '2026-12-20'
            log.append('68534 東京 6/29 一般発売に予定枚数終了の印')
    nl = '\r\n' if '\r\n' in text[:s] else '\n'
    io.open(p, 'w', encoding='utf-8', newline='').write(text[:s] + C.dump(E, C.is_compact(text), nl) + text[end:])
finally:
    os.remove(LK)
io.open(R + 'tmp/x1220/fix3.txt', 'w', encoding='utf-8').write('\n'.join(log))
print('\n'.join(log))
