# -*- coding: utf-8 -*-
# 12/12 X 準備で見つけた：NMB48劇場の公演 61997・61998・61999 が ぴあの札「お笑い」だけ（よしもとの劇場）
#  札＋中身を両方（memory feedback_genre_both_when_unclear）＝札の owarai はそのまま・idol を足す（鍵の中）
import io, os, sys, time
R = 'C:/Users/user/oshinavi/'
os.chdir(R)
sys.path.insert(0, R + 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
IDS = {61997, 61998, 61999}
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_nmb'); os.close(fd); break
    except FileExistsError:
        time.sleep(5)
try:
    src = io.open('index.html', encoding='utf-8', newline='').read()
    s0, end, E = C.locate(src)
    n = 0
    for e in E:
        if e['id'] in IDS:
            if e.get('artist') != 'NMB48' or e.get('genre') != 'owarai':
                print('前と違うので触らない', e['id'], e.get('artist'), e.get('genre')); continue
            for key in ('extraGenres', '_extraGenres'):
                x = list(e.get(key) or [])
                if 'idol' not in x:
                    x.append('idol')
                e[key] = x
            e['_genreBySearch'] = '12/12 X 準備：ぴあの札はお笑い（よしもとの劇場）・中身は NMB48 劇場のアイドルの公演＝札＋中身を両方'
            n += 1
    out = src[:s0] + C.dump(E, C.is_compact(src), '\r\n') + src[end:]
    assert out.count('\r\r\n') == 0
    io.open('index.html', 'w', encoding='utf-8', newline='').write(out)
    print('直した', n)
finally:
    os.remove(LK)
