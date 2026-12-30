# -*- coding: utf-8 -*-
# 2027/1/4(月)発売のまとめ2本の歌詞
#   お笑い「止まらないだるまさん」／J-POP・アイドル「窓にかいた星」
import io, json, os, re, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
P, D = 'tmp/x1230/vid/', 'tmp/x1231/vid/'
with io.open(P + 'readings.json', encoding='utf-8') as f: R = json.load(f)
R.update({'サノライブ': 'さの らいぶ', '春とヒコーキ 土岡': 'はると ひこーき つちおか', 'サツマカワRPG': 'さつまかわ あーる ぴー じー',
          'ストレッチーズ': 'すとれっちーず', 'インテイク': 'いんていく', '寺田寛明': 'てらだ ひろあき',
          '武部聡志': 'たけべ さとし', '河口恭吾': 'かわぐち きょうご', 'ØMI': 'おみ', 'Luce Twinkle Wink☆': 'るーちぇ とぅいんくる うぃんく',
          'Arakezuri': 'あらけずり', 'タイトル未定': 'たいとる みてい', 'アイマイ！': 'あいまい'})
with io.open(D + 'readings.json', 'w', encoding='utf-8') as f: json.dump(R, f, ensure_ascii=False, indent=1)
def run(a):
    p = subprocess.run([sys.executable, '-X', 'utf8'] + a, capture_output=True, text=True, encoding='utf-8', errors='replace')
    print(a, p.returncode, p.stdout[-500:], p.stderr[-800:])
s = io.open(P + 'lyrics0103.py', encoding='utf-8').read()
for x, y in (("'2027-01-03'", "'2027-01-04'"), ('0103', '0104'), ('tmp/x1230/vid/', D), ('1/3(日)', '1/4(月)'),
             ("TIME = {", "TIME = {'15:00': 'ごご さんじ', '22:10': 'よる じゅうじ じゅっぷん', '22:20': 'よる じゅうじ にじゅっぷん', ")):
    assert x in s, x
    s = s.replace(x, y)
a, b = s.index('SONGS = {'), s.index('READ = json.load')
s = s[:a] + r'''SONGS = {
    'owarai': {
        'rows': ['rows0104_owarai.json'],
        'story': ['だるまさんが ころんだら とまらなくなって まちじゅうを ころがってったの',
                  'さかの したで ぶんちゃんと ららちゃんが ざぶとん かかえて まってたわ'],
        'head': 'いちがつ よっかの はつばいの おわらいの ちけっと いうわよ',
        'lines': [
            ('22:00', 74131, '@@サノライブ@@', '東京', False, False),
            ('22:00', 74131, '@@春とヒコーキ 土岡@@', '東京', False, False),
            ('22:10', 74135, '@@サツマカワRPG@@', '東京', False, False),
            ('22:10', 74135, '@@ストレッチーズ@@', '東京', False, False),
            ('22:20', 74136, '@@インテイク@@', '東京', False, False),
            ('22:20', 74136, '@@寺田寛明@@', '東京', False, False),
        ],
        'pre': ['こうえんと げいにんさんの しょうかいも のせてるわ'],
        'chorus': ['うりばまで あんないするのは おしなび', 'おしなびで なまえを けんさくしてね', 'おしなび どっと じぇーぴー なのよ'],
    },
    'jpop': {
        'rows': ['rows0104_jpop_rock_utaite.json', 'rows0104_idol.json'],
        'story': ['こおった まどに ゆびで ほしを かいたら ほんものの ほしが あそびに きたの',
                  'いっしょに うたったら まどの こおりが きらきら おとに なったわ'],
        'head': 'いちがつ よっかの はつばいの じぇいぽっぷと あいどるの ちけっと いうわね',
        'lines': [
            ('10:00', 68465, '@@武部聡志@@', '北海道', True, False),
            ('10:00', 73817, '@@河口恭吾@@', '大阪', False, False),
            ('15:00', 71693, '@@ØMI@@', '愛知', True, True),
            ('18:00', 73489, '@@Luce Twinkle Wink☆@@', '東京', False, False),
            ('20:00', 71508, '@@Arakezuri@@', '東京', False, False),
            ('21:00', 72659, '@@タイトル未定@@', '北海道', False, False),
            ('22:00', 70648, '@@アイマイ！@@', '東京', False, False),
        ],
        'pre': ['こうえんと あーてぃすとの しょうかいも のせてるわ'],
        'chorus': ['うりばまで あんないするのは おしなび', 'おしなびで なまえを けんさくしてね', 'おしなび どっと じぇーぴー なんだわ'],
    },
}
''' + s[b:]
with io.open(D + 'lyrics0104.py', 'w', encoding='utf-8') as f: f.write(s)
run([D + 'lyrics0104.py'])
print(io.open(D + 'lyrics0104_check.txt', encoding='utf-8').read())
for k in ('owarai', 'jpop'): print('=====', k); print(io.open(D + 'suno_%s_0104j.txt' % k, encoding='utf-8').read())
