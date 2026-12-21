# -*- coding: utf-8 -*-
# 69919 センダイガールズプロレスリング：ぴあの一般発売は「予定枚数終了」（WebFetch と生の HTML の2通りで一致）＝売り切れの印・飛び先をぴあのページに
import io, os, sys, time
R = 'C:/Users/user/oshinavi/'
sys.path.insert(0, R + 'tools')
import compact_events as C
LK = R + 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix69919'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    p = R + 'index.html'
    text = io.open(p, encoding='utf-8', newline='').read()
    s, end, E = C.locate(text)
    e = [x for x in E if x['id'] == 69919][0]
    assert len(e['tickets']) == 1
    t = e['tickets'][0]
    assert t['type'].startswith('一般発売') and not t.get('soldout')
    t['soldout'] = True; t['soldoutSince'] = '2026-12-21'
    t['url'] = 'https://t.pia.jp/pia/event/event.do?eventCd=2692103'
    nl = '\r\n' if '\r\n' in text[:s] else '\n'
    io.open(p, 'w', encoding='utf-8', newline='').write(text[:s] + C.dump(E, C.is_compact(text), nl) + text[end:])
finally:
    os.remove(LK)
print('69919', t)
