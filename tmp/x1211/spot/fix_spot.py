# -*- coding: utf-8 -*-
# 12/11 抜き打ち 🟠 の直し（鍵の中・係が売り場で読んだ名前だけ）
#  62996 限界ヲタク収容所 出演者（公演名のまま→TIGET の出演8組）／62811 夜更かし貴婦人倶楽部（苺恋みう・凸子チャン）
#  45053 電気赤味噌（e+ の出演 GRACE・千井塔子・山田直子・田村直美）／4339 長澤知之（県に北海道・会場に LIQUIDROOM＝枠に無い・宮城と福岡の会場が無い）
import io, os, sys, time
R = 'C:/Users/user/oshinavi/'
os.chdir(R)
sys.path.insert(0, R + 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
FIX = {
    62996: {'artist': 'Rainbow moon／空華なも／空咲璃愛／BIS CODE／あいどっぐる／まる子／らいあ→ちゅ→ん／Re:LIVE'},
    62811: {'artist': '夜更かし貴婦人倶楽部／苺恋みう／凸子チャン'},
    45053: {'artist': '電気赤味噌／GRACE／千井塔子／山田直子／田村直美'},
    4339: {'prefecture': '宮城・岡山・福岡・東京', 'venue': '全国ツアー（岡山・城下公会堂 in KOTYAE／retro Back Page／LIV LABO／大手町三井ホール）'},
}
OLD = {62996: ('artist', '限界ヲタク収容所Vol.10 -Christmas Live-'), 62811: ('artist', '夜更かし貴婦人倶楽部'),
       45053: ('artist', '電気赤味噌'), 4339: ('prefecture', '宮城・北海道・岡山・福岡・東京')}
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'spot1211_fix'); os.close(fd); break
    except FileExistsError:
        time.sleep(5)
try:
    src = io.open('index.html', encoding='utf-8', newline='').read()
    s0, end, E = C.locate(src)
    n = 0
    for e in E:
        if e['id'] in FIX:
            k, v = OLD[e['id']]
            if e.get(k) != v:
                print('前と違うので触らない', e['id'], e.get(k)); continue
            e.update(FIX[e['id']]); n += 1
    out = src[:s0] + C.dump(E, C.is_compact(src), '\r\n') + src[end:]
    assert out.count('\r\r\n') == 0
    io.open('index.html', 'w', encoding='utf-8', newline='').write(out)
    print('直した', n)
finally:
    os.remove(LK)
