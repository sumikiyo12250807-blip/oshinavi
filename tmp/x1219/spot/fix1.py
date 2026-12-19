# -*- coding: utf-8 -*-
# 12/19 抜き打ち 組1 の直し（result_1.md）
#  49501 Blessed vol.23（TIGET）：売り場に UMA がいない・ヘルツ・イグナイトがいる
#  39930 爆笑!お笑いエンタメライブ in 名古屋（ぴあ）：ぴあの出演14組にハンジロウがいない
import io, os, sys, time
R = 'C:/Users/user/oshinavi/'
sys.path.insert(0, R + 'tools')
import compact_events as C
LK = R + 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'spot_1219_fix1'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    p = R + 'index.html'
    text = io.open(p, encoding='utf-8', newline='').read()
    s, end, E = C.locate(text)
    by = {e['id']: e for e in E}
    n = 0
    e = by[49501]
    a = e['artist'].split('／')
    assert 'UMA' in a and 'ヘルツ・イグナイト' not in a, a
    e['artist'] = '／'.join('ヘルツ・イグナイト' if x == 'UMA' else x for x in a); n += 1
    e = by[39930]
    a = e['artist'].split('／')
    assert 'ハンジロウ' in a, a
    e['artist'] = '／'.join(x for x in a if x != 'ハンジロウ'); n += 1
    nl = '\r\n' if '\r\n' in text[:s] else '\n'
    new = text[:s] + C.dump(E, C.is_compact(text), nl) + text[end:]
    io.open(p, 'w', encoding='utf-8', newline='').write(new)
finally:
    os.remove(LK)
io.open(R + 'tmp/x1219/spot/fix1.txt', 'w', encoding='utf-8').write('直した %d\n' % n)
print('直した', n)
