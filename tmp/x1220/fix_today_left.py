# -*- coding: utf-8 -*-
# 12/20 昼：10:00発売のまま締切の無かった枠を、係が売り場で読んだ文字どおりに直す（today_left_result.md）
#  ぴあ 5枠＝販売期間の終わり／e+ 61860 亀井聖矢＝4/6・4/7 とも予定枚数終了
import io, os, sys, time
R = 'C:/Users/user/oshinavi/'
sys.path.insert(0, R + 'tools')
import compact_events as C
END = {67223: ('2027-04-16', '4/16 19:00'), 67224: ('2027-05-14', '5/14 19:00'), 67225: ('2027-06-11', '6/11 19:00'),
       68188: ('2027-02-19', '2/19 23:59'), 69222: ('2027-02-12', '2/12 23:59')}
LK = R + 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_today_left_1220'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
log = []
try:
    p = R + 'index.html'
    text = io.open(p, encoding='utf-8', newline='').read()
    s, end, E = C.locate(text)
    by = {e['id']: e for e in E}
    for i, (d, lab) in END.items():
        n = 0
        for t in by[i]['tickets']:
            if t.get('type', '').endswith('12/20 10:00発売'):
                t['type'] = t['type'][:-len('12/20 10:00発売')] + '〜' + lab
                t['date'] = d
                t.setdefault('startDate', '2026-12-20')
                n += 1
        log.append('%d 締切 %s（%d枠）' % (i, lab, n))
    n = 0
    for t in by[61860]['tickets']:
        if t.get('type', '').endswith('12/20 10:00発売'):
            t['type'] = t['type'][:-len('12/20 10:00発売')] + '〜4/3 18:00'
            t['date'] = '2027-04-03'
            t['soldout'] = True
            t['soldoutSince'] = '2026-12-20'
            n += 1
    log.append('61860 予定枚数終了（%d枠）' % n)
    nl = '\r\n' if '\r\n' in text[:s] else '\n'
    io.open(p, 'w', encoding='utf-8', newline='').write(text[:s] + C.dump(E, C.is_compact(text), nl) + text[end:])
finally:
    os.remove(LK)
io.open(R + 'tmp/x1220/fix_today_left.txt', 'w', encoding='utf-8').write('\n'.join(log))
print('\n'.join(log))
