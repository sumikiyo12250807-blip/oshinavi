# -*- coding: utf-8 -*-
# 12/12 抜き打ち 🟠 の直し（鍵の中・係が売り場で読んだ名前だけ）
#  63733 SLINGRIM 出演者（公演名のまま→TIGET の出演4組）／64237 ANISAMA FUKUOKA 2027（公演名のまま→ぴあの出演20組）
#  62272 NBAバレエ団（チケットペイの札 Drama,Event のまま・中身はバレエ＝札＋中身を両方＝classic・dance を足す）
#  64358 りさぽん 3デイズ（会場名の重なりを1つに・県は pref_from_city_word が入れる）
import io, os, sys, time
R = 'C:/Users/user/oshinavi/'
os.chdir(R)
sys.path.insert(0, R + 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
ANI = 'Ave Mujica／angela／上坂すみれ／奥井雅美／小倉唯／きただにひろし／TrySail／プリキュアシンガーズ／BLUE ENCOUNT／FLOW／i☆Ris／オーイシマサヨシ／JAM Project／鈴木このみ／茅原実里／氷川きよし＋KIINA.／MyGO!!!!!／May\'n／ヤバイTシャツ屋さん／ReoNa'
FIX = {
    63733: {'artist': 'SLINGRIM／CUTMANS／YOMOSUGARA／イチバンボシ'},
    64237: {'artist': ANI},
    64358: {'venue': '秋葉原Galaxy／SOUNDNOTE AKIHABARA'},
}
OLD = {63733: ('artist', 'SLINGRIM 『MILES TO YOU TOUR 2027』初日 〜佐倉編〜'), 64237: ('artist', 'ANISAMA FUKUOKA 2027'),
       64358: ('venue', '秋葉原Galaxy / SOUNDNOTE AKIHABARA／秋葉原Galaxy／SOUNDNOTE AKIHABARA'), 62272: ('genre', 'engeki')}
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'spot1212_fix'); os.close(fd); break
    except FileExistsError:
        time.sleep(5)
try:
    src = io.open('index.html', encoding='utf-8', newline='').read()
    s0, end, E = C.locate(src)
    n = 0
    for e in E:
        if e['id'] in OLD:
            k, v = OLD[e['id']]
            if e.get(k) != v:
                print('前と違うので触らない', e['id'], e.get(k)); continue
            if e['id'] == 62272:
                for key in ('extraGenres', '_extraGenres'):
                    x = list(e.get(key) or [])
                    for g in ('classic', 'dance'):
                        if g not in x:
                            x.append(g)
                    e[key] = x
                e['_genreBySearch'] = '12/12 抜き打ち：チケットペイの札は Drama,Event・中身はバレエ（NBAバレエ団「クラシック・バレエの神髄」）＝札＋中身を両方'
            else:
                e.update(FIX[e['id']])
            n += 1
    out = src[:s0] + C.dump(E, C.is_compact(src), '\r\n') + src[end:]
    assert out.count('\r\r\n') == 0
    io.open('index.html', 'w', encoding='utf-8', newline='').write(out)
    print('直した', n)
finally:
    os.remove(LK)
