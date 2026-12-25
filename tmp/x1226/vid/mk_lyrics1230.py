# -*- coding: utf-8 -*-
# 12/30(水)発売のまとめ2本の歌詞＝昨日の rows1230.py・lyrics1229.py を写して、行を今の index.html から作り直す
#   お笑い「押し入れに住んでいた、今年のおうま」／J-POP・ロック・アイドル「影の冬休み」
#   新着（genre=new）に残っている分も _genre で拾う（振り分けは朝の便）
import io, json, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
S, D = 'tmp/x1225/vid/', 'tmp/x1226/vid/'
R = json.load(io.open(S + 'readings.json', encoding='utf-8'))
R.update({'ロングコートダディ': 'ろんぐこーとだでぃ', 'コットン': 'こっとん', 'ドンデコルテ': 'どんでこるて', 'マヂカルラブリー': 'まぢかるらぶりー',
          'ヘンダーソン': 'へんだーそん', 'ママタルト': 'ままたると', 'INUWASI': 'いぬわし', 'FEST VAINQUEUR': 'ふぇすと ヴァンクール',
          'NOB FROM CURIO': 'のぶ ふろむ きゅりお', 'CODE:XIII': 'こーど さーてぃーん'})
json.dump(R, io.open(D + 'readings.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
def sub(s, pairs):
    for x, y in pairs:
        assert x in s, x
        s = s.replace(x, y)
    return s
r = sub(io.open(S + 'rows1230.py', encoding='utf-8').read(), [
    ('tmp/x1225/vid/', D),
    ("if e.get('genre') not in G:", "if (e.get('_genre') if e.get('genre') == 'new' else e.get('genre')) not in G:")])
io.open(D + 'rows1230.py', 'w', encoding='utf-8').write(r)
def run(*a):
    p = subprocess.run([sys.executable, '-X', 'utf8', *a], capture_output=True, text=True, encoding='utf-8', errors='replace')
    if p.returncode:
        print(a, p.stderr[-1500:]); sys.exit(1)
    return p.stdout
for g in ('owarai', 'jpop,rock', 'idol'):
    run(D + 'rows1230.py', g)
s = sub(io.open(S + 'lyrics1229.py', encoding='utf-8').read(), [
    ('tmp/x1225/vid/', D), ("'2026-12-29'", "'2026-12-30'"), ('lyrics1229_check', 'lyrics1230_check'),
    ("'suno_%s_1229j.txt'", "'suno_%s_1230j.txt'"), ("'suno_%s_1229.txt'", "'suno_%s_1230.txt'")])
a, b = s.index('SONGS = {'), s.index('READ = json.load')
s = '''# -*- coding: utf-8 -*-
# 12/30(水)発売のまとめ2本の歌詞（mk_lyrics1230.py で写した）
''' + s[s.index('import io'):a] + r'''SONGS = {
    'owarai': {
        'rows': ['rows1230_owarai.json'],
        'story': ['おおそうじで おしいれを あけたら ことしの おうまが すんでたの',
                  'ららちゃんの しっぽで はっくしょん おくから きょねんの へびも でてきたわ'],
        'head': 'じゅうにがつ さんじゅうにちの はつばいの おわらいの ちけっと いうわよ',
        'lines': [
            ('10:00', 70019, '@@ロングコートダディ@@', '東京', False, False),
            ('10:00', 70041, '@@コットン@@', '東京', False, False),
            ('10:00', 71691, '@@ドンデコルテ@@', '宮城', False, True),
            ('10:00', 72703, '@@チョコレートプラネット@@', '東京', False, False),
            ('10:00', 72715, '@@マヂカルラブリー@@', '埼玉', False, False),
            ('10:00', 72688, '@@エバース@@', '静岡', False, False),
            ('10:00', 72690, '@@ヘンダーソン@@', '静岡', False, False),
            ('12:00', 68346, '@@ママタルト@@', '東京', False, False),
        ],
        'pre': ['こうえんと げいにんさんの しょうかいも のせてるわ'],
        'chorus': ['うりばまで あんないするのは おしなび', 'おしなびで なまえを けんさくしてね', 'おしなび どっと じぇーぴー だわよ'],
    },
    'jpop': {
        'rows': ['rows1230_jpop_rock.json', 'rows1230_idol.json', 'rows1230_owarai.json'],
        'story': ['あさ おきたら わたしの かげが たびに でちゃってたの',
                  'むかえに いったら ひやけして きんいろに ひかってたわ'],
        'head': 'じゅうにがつ さんじゅうにちの はつばいの じぇいぽっぷと ろっくと あいどるの ちけっと いうわね',
        'lines': [
            ('10:00', 69992, '@@NMB48@@', '大阪', False, False),
            ('12:00', 37693, '@@FEST VAINQUEUR@@', '大阪', False, True),
            ('20:00', 65250, '@@INUWASI@@', '東京', False, False),
            ('21:00', 71034, '@@NOB FROM CURIO@@', '大阪', False, False),
            ('21:30', 68243, '@@ツヅリカ@@', '東京', False, False),
            ('22:00', 71205, '@@CODE:XIII@@', '東京', False, False),
        ],
        'pre': ['こうえんと あーてぃすとの しょうかいも のせてるわ'],
        'chorus': ['うりばまで あんないするのは おしなび', 'おしなびで なまえを けんさくしてね', 'おしなび どっと じぇーぴー よ'],
    },
}
''' + s[b:]
io.open(D + 'lyrics1230.py', 'w', encoding='utf-8').write(s)
print(run(D + 'lyrics1230.py'))
print(io.open(D + 'lyrics1230_check.txt', encoding='utf-8').read())
for k in ('owarai', 'jpop'):
    print('=====', k); print(io.open(D + 'suno_%s_1230j.txt' % k, encoding='utf-8').read())
