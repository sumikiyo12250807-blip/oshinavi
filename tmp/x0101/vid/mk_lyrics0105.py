# -*- coding: utf-8 -*-
# 2027/1/5(火)発売のまとめ2本の歌詞（頭と途中は風流に＝情景と語りかけ・出来事は絵にまかせる）
#   お笑い「重箱アパートのお引っ越し」／J-POP・アイドル「名前のない年賀状」
import io, json, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
P, D = 'tmp/x1231/vid/', 'tmp/x0101/vid/'
with io.open(P + 'readings.json', encoding='utf-8') as f: R = json.load(f)
R.update({'千原兄弟': 'ちはら きょうだい', 'チュートリアル': 'ちゅーとりある', 'フットボールアワー': 'ふっとぼーるあわー', 'ミルクボーイ': 'みるくぼーい',
          'バッテリィズ': 'ばってりーず', 'スキンヘッドカメラ': 'すきんへっど かめら',
          'ASKA': 'あすか', 'ハンバートハンバート': 'はんばーと はんばーと', '天野なつ': 'あまの なつ', '長谷川萌美': 'はせがわ もえみ',
          'カイジューバイミー': 'かいじゅー ばいみー', 'FES☆TIVE': 'ふぇすてぃぶ', 'MADAME EDWARDA': 'まだむ えどわるだ'})
with io.open(D + 'readings.json', 'w', encoding='utf-8') as f: json.dump(R, f, ensure_ascii=False, indent=1)
s = io.open(P + 'lyrics0104.py', encoding='utf-8').read()
for x, y in (("'2027-01-04'", "'2027-01-05'"), ('0104', '0105'), ('tmp/x1231/vid/', D), ('1/4(月)', '1/5(火)'),
             ("TIME = {", "TIME = {'23:00': 'よる じゅういちじ', ")):
    assert x in s, x
    s = s.replace(x, y)
a, b = s.index('SONGS = {'), s.index('READ = json.load')
T = '東京'
s = s[:a] + r'''SONGS = {
    'owarai': {
        'rows': ['rows0105_owarai.json'],
        'story': ['じゅうばこの ふたを そっと あけたら\nおしょうがつの においが まだ のこってる\nもう いっちゃうのね くろまめさん\nまた らいねんも あそびに きてね',
                  'からっぽに なった おへやにも はるの みどりが やってくるわ'],
        'head': 'いちがつ いつかの はつばいの おわらいの ちけっと いうわね',
        'lines': [
            ('10:00', 71575, '@@博多華丸・大吉@@', '東京', False, False),
            ('10:00', 72719, '@@千原兄弟@@', '東京', False, False),
            ('10:00', 71645, '@@チュートリアル@@', '東京', False, False),
            ('10:00', 71634, '@@フットボールアワー@@', '東京', False, False),
            ('10:00', 72311, '@@ミルクボーイ@@', '大阪', False, True),
            ('10:00', 71991, '@@バッテリィズ@@', '大阪', False, True),
            ('10:00', 71091, '@@すゑひろがりず@@', '千葉', False, True),
            ('10:00', 68713, '@@スキンヘッドカメラ@@', '北海道', False, False),
        ],
        'pre': ['こうえんと げいにんさんの しょうかいも のせてるのよ'],
        'chorus': ['うりばまで あんないするのは おしなび', 'おしなびで なまえを けんさくしてね', 'おしなび どっと じぇーぴー なのよね'],
    },
    'jpop': {
        'rows': ['rows0105_jpop_rock_utaite.json', 'rows0105_idol.json'],
        'story': ['ゆうびんうけに こゆきが ひとひら\nなまえの ない ねんがじょう\nどこで まって いて くれるの\nゆきあかりの むこうの ひと',
                  'さむかったでしょう となりに いるわ しろい いきも うたに なるの'],
        'head': 'いちがつ いつかの はつばいの じぇいぽっぷと あいどるの ちけっと いうわよ',
        'lines': [
            ('10:00', 68918, '@@ASKA@@', '東京', True, True),
            ('12:00', 65927, '@@ハンバートハンバート@@', '北海道', True, False),
            ('20:00', 73769, '@@天野なつ@@', '福岡', False, False),
            ('20:00', 74137, '@@長谷川萌美@@', '神奈川', False, False),
            ('21:00', 55653, '@@カイジューバイミー@@', '福岡', False, False),
            ('22:00', 74293, '@@FES☆TIVE@@', '東京', False, False),
            ('23:00', 74164, '@@MADAME EDWARDA@@', '東京', False, False),
        ],
        'pre': ['こうえんと あーてぃすとの しょうかいも のせてるわよ'],
        'chorus': ['うりばまで あんないするのは おしなび', 'おしなびで なまえを けんさくしてね', 'おしなび どっと じぇーぴー だわ'],
    },
}
''' + s[b:]
x = "            ms = re.findall(r'（([^（）\\s]+?) [^（）]*公演', ty)\n"
assert s.count(x) == 1
s = s.replace(x, x + "            m0 = re.match(r'(?:【[^】]*】)?(北海道|東京|大阪|愛知|福岡|岐阜|沖縄|宮城)\\s*(?:SP|S|一般)', ty)\n            if m0: ms = [m0.group(1)]\n")
with io.open(D + 'lyrics0105.py', 'w', encoding='utf-8') as f: f.write(s)
p = subprocess.run([sys.executable, '-X', 'utf8', D + 'lyrics0105.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
print(p.returncode, p.stdout[-300:], p.stderr[-800:])
print(io.open(D + 'lyrics0105_check.txt', encoding='utf-8').read())
for k in ('owarai', 'jpop'): print('=====', k); print(io.open(D + 'suno_%s_0105j.txt' % k, encoding='utf-8').read())
