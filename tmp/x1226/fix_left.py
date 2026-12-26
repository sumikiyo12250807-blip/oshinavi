# -*- coding: utf-8 -*-
# 締切なしで残っていた枠：売り切れの印（4690・59953）／締切の入った同じ枠がある古い枠を外す（42589・43034・55864・66454・66455）
#  ／ぴあ「販売終了」（7326・8405＝12/5・12/6 の過ぎた公演、55969、57012 の5部6部）は枠を外す。カードは消さない
import io, os, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
T = '2026-12-26'
SO = {4690, 59953}; OFF = {42589, 43034, 55864, 66454, 66455, 7326, 8405, 57012}
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_left'); os.close(fd); break
    except FileExistsError:
        time.sleep(2)
try:
    h = io.open('index.html', encoding='utf-8', newline='').read(); E = C.load(h)
    for e in E:
        if e['id'] not in SO | OFF:
            continue
        nd = [t for t in e['tickets'] if t.get('startDate') and t['startDate'] < T and t['type'].endswith('発売') and t['date'] == t['startDate'] and not t.get('soldout')]
        for t in nd:
            if e['id'] in SO:
                t['soldout'] = True; t['soldoutSince'] = T; print('印', e['id'], t['type'])
            else:
                e['tickets'].remove(t); print('外', e['id'], t['type'])
        assert e['tickets']
    s, end, _ = C.locate(h); x = h[:s] + C.dump(E, C.is_compact(h), '\r\n') + h[end:]
    assert '\r\r\n' not in x and x.rstrip().endswith('</html>')
    io.open('index.html', 'w', encoding='utf-8', newline='').write(x)
finally:
    os.remove(LK)
