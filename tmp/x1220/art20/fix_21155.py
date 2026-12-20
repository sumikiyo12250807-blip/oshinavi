# -*- coding: utf-8 -*-
# 12/20 独立FC 🔴：21155 三山ひろし 広島 5/24 の e+ 先着一般発売の締切 登録 5/20 → e+ の表示 R9年 5/17(月) 18:00
# 根拠 https://eplus.jp/sf/detail/0982430001-P0030327P021001
import io, os, sys, time
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
P = 'C:/Users/user/oshinavi/index.html'
L = 'C:/Users/user/oshinavi/tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(L, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_21155'); os.close(fd); break
    except FileExistsError:
        time.sleep(5)
try:
    text = io.open(P, encoding='utf-8', newline='').read()
    s, end, E = C.locate(text)
    n = 0
    for e in E:
        if e['id'] != 21155:
            continue
        for t in e['tickets']:
            if 'P0030327P021001' in (t.get('url') or ''):
                print('前', t)
                assert t['type'].endswith('12/24 10:00発売')
                t['date'] = '2027-05-17'
                t['type'] = t['type'] + '〜R9年 5/17 18:00'
                print('後', t)
                n += 1
    assert n == 1
    nl = '\r\n'
    new = text[:s] + C.dump(E, C.is_compact(text) if hasattr(C, 'is_compact') else True, nl) + text[end:]
    assert '\r\r\n' not in new
    io.open(P, 'w', encoding='utf-8', newline='').write(new)
    print('書いた')
finally:
    os.remove(L)
