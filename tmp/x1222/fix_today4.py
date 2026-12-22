# -*- coding: utf-8 -*-
# 12/22 昼の番人 gate_today_started の4枠をぴあのページどおりに（today4.txt で確かめた）＝枠に飛び先も入れる
import io, os, sys, time
R = 'C:/Users/user/oshinavi/'
sys.path.insert(0, R + 'tools')
import compact_events as C
FIX = {43023: ('2026-12-24', '〜12/24 23:59', False), 43024: ('2026-12-24', '〜12/24 23:59', False),
       66993: (None, None, True), 70398: ('2027-02-06', '〜R9年 2/6 15:00', False)}
LK = R + 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_today4'); os.close(fd); break
    except FileExistsError:
        time.sleep(5)
log = []
try:
    p = R + 'index.html'
    text = io.open(p, encoding='utf-8', newline='').read()
    s, end, E = C.locate(text)
    by = {e['id']: e for e in E}
    for i, (d, tail, so) in FIX.items():
        e = by[i]
        T = [t for t in e['tickets'] if t.get('startDate') == '2026-12-22' and (t.get('type') or '').endswith('発売') and not t.get('url')]
        assert len(T) == 1, (i, T)
        t = T[0]
        t['url'] = e['links']['pia']
        if so:
            t['soldout'] = True; t['soldoutSince'] = '2026-12-22'
        else:
            t['date'] = d; t['type'] = t['type'] + tail
        log.append('%d %s %s' % (i, t['type'], '売り切れ' if so else t['date']))
    nl = '\r\n' if '\r\n' in text[:s] else '\n'
    io.open(p, 'w', encoding='utf-8', newline='').write(text[:s] + C.dump(E, C.is_compact(text), nl) + text[end:])
finally:
    os.remove(LK)
print('\n'.join(log))
