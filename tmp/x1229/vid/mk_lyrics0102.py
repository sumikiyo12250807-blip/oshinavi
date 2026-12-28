# -*- coding: utf-8 -*-
# 2027/1/2(土)発売のまとめ2本の歌詞＝mk_lyrics0101.py の形
#   お笑い「逃げだした書き初め」／J-POP・アイドル「おふろに着いた宝船」
import io, json, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
P, D = 'tmp/x1228/vid/', 'tmp/x1229/vid/'
EARTH = '--earth' in sys.argv      # アイラブ地球の読みが出典で確かめられた時だけ付ける
DRESS = '--dress' in sys.argv      # Dressing も同じ
R = json.load(io.open(P + 'readings.json', encoding='utf-8'))
R.update({'きのホ。': 'きのぽ', 'P1QUE': 'ぴけ', 'sacra': 'さくら', '部屋BAND': 'へや ばんど', 'ワタナベお笑いライブ': 'わたなべ おわらい らいぶ'})
if EARTH: R['アイラブ地球'] = 'あいらぶ ちきゅう'
if DRESS: R['Dressing'] = 'どれっしんぐ'
json.dump(R, io.open(D + 'readings.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
s = io.open(P + 'lyrics0101.py', encoding='utf-8').read()
for x, y in (("'2027-01-01'", "'2027-01-02'"), ('lyrics0101_check', 'lyrics0102_check'), ("'suno_%s_0101j.txt'", "'suno_%s_0102j.txt'"),
             ("'suno_%s_0101.txt'", "'suno_%s_0102.txt'"), ('tmp/x1228/vid/', 'tmp/x1229/vid/')):
    assert x in s, x
    s = s.replace(x, y)
a, b = s.index('SONGS = {'), s.index('READ = json.load')
s = '''# -*- coding: utf-8 -*-
# 2027/1/2(土)発売のまとめ2本の歌詞（mk_lyrics0102.py で写した）
''' + s[s.index('import io'):a] + r'''SONGS = {
    'owarai': {
        'rows': ['rows0102_owarai.json'],
        'story': ['かきぞめの わらうの もじが はんしから にげだしたの',
                  'ぶんちゃんと ららちゃんが にくきゅうの はんこで つかまえたわ'],
        'head': 'いちがつ ふつかの はつばいの おわらいの ちけっと いうわよ',
        'lines': [
            ('10:00', 70068, '@@見取り図@@', '東京', False, False),
            ('10:00', 73074, '@@COWCOW@@', '東京', False, False),
            ('10:00', 71574, '@@アイラブ地球@@', '愛知', False, False),
            ('10:00', 71386, '@@ワタナベお笑いライブ@@', '東京', False, False),
            ('11:00', 72717, '@@ダイタク@@', '埼玉', True, False),
        ],
        'pre': ['こうえんと げいにんさんの しょうかいも のせてるわ'],
        'chorus': ['うりばまで あんないするのは おしなび', 'おしなびで なまえを けんさくしてね', 'おしなび どっと じぇーぴー なのね'],
    },
    'jpop': {
        'rows': ['rows0102_jpop_rock_utaite.json', 'rows0102_idol.json'],
        'story': ['はつゆめの たからぶねが まちがえて うちの おふろに ついたの',
                  'しちふくじんが ばんどを くんで ゆげの なかで うたってたわ'],
        'head': 'いちがつ ふつかの はつばいの じぇいぽっぷと あいどるの ちけっと いうわね',
        'lines': [
            ('00:00', 68297, '@@Dressing@@', '東京', False, False),
            ('20:00', 73186, '@@部屋BAND@@', '東京', False, False),
            ('21:00', 73432, '@@きのホ。@@', '京都', False, True),
            ('21:00', 73542, '@@P1QUE@@', '東京', False, False),
            ('21:00', 73233, '@@sacra@@', '千葉', True, False),
        ],
        'pre': ['こうえんと あーてぃすとの しょうかいも のせてるわ'],
        'chorus': ['うりばまで あんないするのは おしなび', 'おしなびで なまえを けんさくしてね', 'おしなび どっと じぇーぴー なんだわ'],
    },
}
''' + s[b:]
io.open(D + 'lyrics0102.py', 'w', encoding='utf-8').write(s)
p = subprocess.run([sys.executable, '-X', 'utf8', D + 'lyrics0102.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
print(p.stdout, p.stderr[-1500:]); print(io.open(D + 'lyrics0102_check.txt', encoding='utf-8').read())
for k in ('owarai', 'jpop'): print('=====', k); print(io.open(D + 'suno_%s_0102j.txt' % k, encoding='utf-8').read())
