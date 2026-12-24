# -*- coding: utf-8 -*-
# 県が抜けていた2件：65682 Zepp DiverCity＝東京（zepp.co.jp の住所）／70722 SOUND SPACE DIVA＝愛知（darlia.fanpla.jp の告知・e+ の会場ページの住所）
import io, os, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
for _ in range(9):
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_pref1229'); os.close(fd); break
    except FileExistsError:
        time.sleep(6)
else:
    sys.exit('鍵が空かない＝あとで')
try:
    h = io.open('index.html', encoding='utf-8', newline='').read()
    assert C.is_compact(h), '広がった形＝書かない'
    a, b, ev = C.locate(h)
    n = 0
    for e in ev:
        p = {65682: '東京', 70722: '愛知'}.get(e['id'])
        if not p:
            continue
        assert not e.get('prefecture'), e.get('prefecture')
        e['prefecture'] = p
        for t in e['tickets']:
            assert t['type'].count('（R9年 ') == 1, t['type']
            t['type'] = t['type'].replace('（R9年 ', '（%s R9年 ' % p); n += 1
            print(e['id'], t['type'])
    assert n == 6, n
    new = h[:a] + C.dump(ev, True, '\r\n') + h[b:]
    C.check(h, new, ev)
    io.open('index.html', 'w', encoding='utf-8', newline='').write(new)
    print('ok', len(ev), new.count('\n') == h.count('\n'))
finally:
    os.remove(LK)
