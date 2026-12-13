# -*- coding: utf-8 -*-
# 12/13 抜き打ちの直し（鍵の中・係が売り場で読み、🔴はあたしが e+ の生の文字で読み直した分だけ）
#  🔴31897 海宝直人：e+ で受付中なのに売り切れの印＝12/19・12/20 13:00・12/29・12/30 13:00 の4枠の印を外す（たまたま見つけた再開は載せ直す）
#        愛知 COMTEC PORTBASE の e+ 先着一般（受付中）3枠を足す（P0030034）
#  🟠出演者：33387 rockin'on sonic（ぴあの8組）・17260 SOUTH YAAD（ぴあの33組）・64659 劇団カルタ（CoRich の6人）
#        56933 壽 初春歌舞伎（演目が出演者の欄に混ざっていた＝役者だけに）・65252 VSなごよし（「百冊　他」→「百冊」）
#  🟠ジャンル（札＋中身を両方）：21125 New Sax Edition（TIGET の札 ジャズ／フュージョン＝jazz を足す）・57009 THE EMPTY STAGE（ぴあの札は野球・中身はお笑い＝owarai を足す）
import io, os, sys, time
R = 'C:/Users/user/oshinavi/'
os.chdir(R)
sys.path.insert(0, R + 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
OLD = {
    33387: ('artist', 'rockin’on sonic 2027'),
    17260: ('artist', 'SOUTH YAAD MUZIK 大忘年会 2026'),
    64659: ('artist', '劇団カルタ'),
    56933: ('artist', '中村鴈治郎／片岡孝太郎／片岡愛之助／市川中車／中村壱太郎／中村種之助／中村歌之助　ほか／一／寿曽我対面（ことぶきそがのたいめん）／二／義経千本桜（よしつねせんぼんざくら）渡海屋・大物浦／三／鷺娘（さぎむすめ）'),
    65252: ('artist', 'バリカタ友情飯／狛犬／オニイチャン／紅点／かにチャーハン／ペニックス／百冊　他／中山マサキ'),
    21125: ('genre', 'yougaku'),
    57009: ('genre', 'sports'),
    31897: ('artist', '海宝直人'),
}
ART = {
    33387: 'BLOC PARTY／DINOSAUR JR.／KIM GORDON／VIOLET GROHL／SUEDE／PALE WAVES／KULA SHAKER／DOVE ELLIS',
    17260: 'NG HEAD／RYO the SKYWALKER／JUMBO MAATCH／BOXER KID／CHEHON／EXPRESS／GUAN CHAI／NOISE VIBEZ／寿君／TAK-Z／RAY／ARM STRONG／KYO虎／775／MOTOMAN／HEAD BAD／POWER WAVE／一景／Jr.SANTA／AIHAL／しこり＋／LEEGA／LOIDA／LIZEMAN／BURN DOWN／MIGHTY JAM ROCK／SCORPION／KING JAM／RODEM CYCLONE／LIFE STYLE／FLASH LIGHT／GREEN WAVE CREW／BACK ROLL',
    64659: '劇団カルタ／大角優翼／新里乃愛／豊田陸人／中前賢人／松村優里奈／吉田那央',
    56933: '中村鴈治郎／片岡孝太郎／片岡愛之助／市川中車／中村壱太郎／中村種之助／中村歌之助',
    65252: 'バリカタ友情飯／狛犬／オニイチャン／紅点／かにチャーハン／ペニックス／百冊／中山マサキ',
}
ADDG = {21125: ('jazz', 'TIGET の札 ジャズ／フュージョン'), 57009: ('owarai', 'ぴあの札は「スポーツ 野球」・中身は吉本のお笑いライブ')}
UNSOLD = {'4314930004-P0030005P021009', '4314930004-P0030005P021003', '4314930004-P0030005P021015', '4314930004-P0030005P021007'}
AICHI = 'https://eplus.jp/sf/detail/2241480001-P0030034'
NEW_T = [
    {'type': '先着一般発売（愛知 R9年 1/10 13:00公演）〜1/9 18:00', 'date': '2027-01-09', 'url': AICHI, 'startDate': '2026-11-28'},
    {'type': '先着一般発売（愛知 R9年 1/10 18:00公演）〜1/9 18:00', 'date': '2027-01-09', 'url': AICHI, 'startDate': '2026-11-28'},
    {'type': '先着一般発売（愛知 R9年 1/11公演）〜1/10 18:00', 'date': '2027-01-10', 'url': AICHI, 'startDate': '2026-11-28'},
]
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'spot1213_fix'); os.close(fd); break
    except FileExistsError:
        time.sleep(5)
try:
    src = io.open('index.html', encoding='utf-8', newline='').read()
    s0, end, E = C.locate(src)
    n = 0
    for e in E:
        i = e['id']
        if i not in OLD:
            continue
        k, v = OLD[i]
        if e.get(k) != v:
            print('前と違うので触らない', i, e.get(k)); continue
        if i in ART:
            e['artist'] = ART[i]
        if i in ADDG:
            g, why = ADDG[i]
            for key in ('extraGenres', '_extraGenres'):
                x = list(e.get(key) or [])
                if g not in x:
                    x.append(g)
                e[key] = x
            e['_genreBySearch'] = '12/13 抜き打ち：' + why + '＝札＋中身を両方'
        if i == 31897:
            m = 0
            for t in e['tickets']:
                u = (t.get('url') or '').rsplit('/', 1)[-1]
                if u in UNSOLD and t.get('soldout'):
                    t.pop('soldout', None); t.pop('soldoutSince', None); m += 1
            have = {t['type'] for t in e['tickets']}
            for t in NEW_T:
                if t['type'] not in have:
                    e['tickets'].append(dict(t)); m += 1
            print('海宝直人 枠の直し', m)
        n += 1
    out = src[:s0] + C.dump(E, C.is_compact(src), '\r\n') + src[end:]
    assert out.count('\r\r\n') == 0
    io.open('index.html', 'w', encoding='utf-8', newline='').write(out)
    print('直したカード', n)
finally:
    os.remove(LK)
