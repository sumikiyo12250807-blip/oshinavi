# -*- coding: utf-8 -*-
# 12/31 の文のページ・公開用・表紙の道具を 12/30 から写す（インスタ用のフォルダは動画ができてから）
import io, subprocess, sys
S, T = 'C:/Users/user/oshinavi/tmp/x1226/vid/', 'C:/Users/user/oshinavi/tmp/x1227/vid/'
io.open(T + 'sns_note1231.txt', 'w', encoding='utf-8').write(
    '動画はまだできていません（絵の見本の OK 待ち）。文は先に作った分です。お話の場面と表紙の絵は、動画ができたら合わせ直します。いまの表紙は見本の絵で作った仮のものです。')
def sub(t, pairs):
    for a, b in pairs:
        assert a in t, a
        t = t.replace(a, b)
    return t
for f in ('sns_page', 'pub_sns'):
    t = io.open(S + f + '1230.py', encoding='utf-8').read()
    t = t.replace("'12/29' not in s", "'12/@@' not in s").replace('x1226', 'x1227').replace('1230', '1231').replace('12/30', '12/31').replace('12月30日', '12月31日').replace('12/@@', '12/30')
    compile(t, f, 'exec')
    io.open(T + f + '1231.py', 'w', encoding='utf-8').write(t)
t = io.open(S + 'thumb1230.py', encoding='utf-8').read()
t = sub(t, [
    ("DL + 'oshiire_owarai_1230_%s.png' % OP", "DL + 'daiku_owarai_1231_%s.png' % OP"),
    ("DL + 'kage_jpop_1230_%s.png' % JP", "DL + 'daiku_jpop_1231_%s.png' % JP"),
    ("'mihon2'", "'mihon1'"), ('12/30(水)', '12/31(木)'),
    ('朝10時・昼12時の発売', '朝10時の発売'), ('押し入れに 今年のおうま！', '大晦日の 大合唱！'),
    ("['ロングコートダディ', 'エバース', 'チョコレートプラネット', 'コットン']", "['ザ・プラン9', 'エバース', '中山功太', 'エグい速さ']"),
    ("'J-POP・ロック・アイドル'", "'J-POP・アイドル・歌い手'"),
    ('朝10時・昼12時・夜の発売', '朝10時・夜の発売'), ('影の冬休み', '星空の 大合唱'),
    ("['NMB48', 'FEST VAINQUEUR', 'INUWASI', 'ツヅリカ']", "['The Novembers', '鶴町憐', 'MAGICAL SPEC', 'VILLAINS HOUSE']"),
    ('x1226', 'x1227'), ('oshinavi_1230_', 'oshinavi_1231_'), ('thumb_1230', 'thumb_1231')])
io.open(T + 'thumb1231.py', 'w', encoding='utf-8').write(t)
for f in ('thumb1231.py', 'sns_page1231.py', 'pub_sns1231.py'):
    p = subprocess.run([sys.executable, '-X', 'utf8', T + f], capture_output=True, text=True, encoding='utf-8')
    print(f, p.returncode, p.stdout.strip(), p.stderr[-600:])
