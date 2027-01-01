# -*- coding: utf-8 -*-
# 2027/1/6(水)発売のまとめ2本の歌詞（新しい形：お笑い＝優しさで解決するお話／J-POP＝お話なし・聞く人への優しい言葉）
import io, json, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
P, D = 'tmp/x0101/vid/', 'tmp/x0102/vid/'
with io.open(P + 'readings.json', encoding='utf-8') as f: R = json.load(f)
R.update({'めぞん 吉野': 'めぞん よしの', '金魚番長': 'きんぎょ ばんちょう', 'ザンゾウ': 'ざんぞう', 'モグライダーともしげ': 'もぐらいだー ともしげ', '松元ヒロ': 'まつもと ひろ',
          '稲場愛香': 'いなば まなか', '岡村和義': 'おかむら かずよし', 'EXILE AKIRA': 'えぐざいる あきら', '花いろは': 'はないろは', 'Blueberry Girls': 'ぶるーべりー がーるず'})
with io.open(D + 'readings.json', 'w', encoding='utf-8') as f: json.dump(R, f, ensure_ascii=False, indent=1)
s = io.open(P + 'lyrics0105.py', encoding='utf-8').read()
for x, y in (("'2027-01-05'", "'2027-01-06'"), ('0105', '0106'), (P, D), ('1/5(火)', '1/6(水)'),
             # コンビの片方だけの出演を「コンビの別の県」と数えないよう、名前はぴったり同じだけ
             ("_n(p).startswith(_n(name))", "_n(p) == _n(name)")):
    assert x in s, x
    s = s.replace(x, y)
a, b = s.index('SONGS = {'), s.index('READ = json.load')
s = s[:a] + r'''SONGS = {
    'owarai': {
        'rows': ['rows0106_owarai.json'],
        'story': ['しおの かおりが ふわりと ゆれて\nまいごの ひとみが まどに うつるの\nおせきを つめれば だいじょうぶよ\nうみの みえる えきまで いっしょに いくわ',
                  'つまずいた ひには だれかの てが そっと となりに あるものよ'],
        'head': 'いちがつ むいかの はつばいの おわらいの ちけっと いうわよ',
        'lines': [
            ('10:00', 73845, '@@めぞん 吉野@@', '千葉', False, False),
            ('10:00', 73847, '@@金魚番長@@', '東京', False, False),
            ('10:00', 73848, '@@ゼロカラン@@', '東京', False, False),
            ('10:00', 73626, '@@ザンゾウ@@', '東京', False, False),
            ('10:00', 72717, '@@ダイタク@@', '埼玉', False, False),
            ('10:00', 66258, '@@モグライダーともしげ@@', '東京', False, False),
            ('11:00', 66963, '@@松元ヒロ@@', '東京', True, False),
            ('11:00', 69744, '@@林家たい平@@', '福島', True, True),
        ],
        'pre': ['こうえんと げいにんさんの しょうかいも のせてるわよ'],
        'chorus': ['うりばまで あんないするのは おしなび', 'おしなびで なまえを けんさくしてね', 'おしなび どっと じぇーぴー なのよ'],
    },
    'jpop': {
        'rows': ['rows0106_jpop_rock_utaite.json', 'rows0106_idol.json'],
        'story': ['つかれた かたに よかぜが ふれて\nとおくで らっぱが めを さますの\nうまく わらえない よるでも いいの\nそのままの あなたで きいて いてね',
                  'いそがなくて いいの あなたの ほはばに おとが よりそうから'],
        'head': 'いちがつ むいかの はつばいの じぇいぽっぷと あいどるの ちけっと いうわね',
        'lines': [
            ('11:00', 47064, '@@尾崎裕哉@@', '北海道', True, False),
            ('11:00', 71883, '@@林部智史@@', '山梨', True, False),
            ('11:00', 71367, '@@稲場愛香@@', '北海道', True, False),
            ('12:00', 71353, '@@岡村和義@@', '埼玉', True, True),
            ('15:00', 73152, '@@EXILE AKIRA@@', '東京', True, False),
            ('20:00', 74717, '@@花いろは@@', '東京', False, False),
            ('22:00', 74902, '@@Blueberry Girls@@', '東京', False, False),
        ],
        'pre': ['こうえんと あーてぃすとの しょうかいも のせてるわ'],
        'chorus': ['うりばまで あんないするのは おしなび', 'おしなびで なまえを けんさくしてね', 'おしなび どっと じぇーぴー だわよ'],
    },
}
''' + s[b:]
for x in ("KANA = {",):
    s = s.replace(x, x + "'山梨': 'やまなし', '福島': 'ふくしま', ", 1)
with io.open(D + 'lyrics0106.py', 'w', encoding='utf-8') as f: f.write(s)
p = subprocess.run([sys.executable, '-X', 'utf8', D + 'lyrics0106.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
print(p.returncode, p.stdout[-300:], p.stderr[-800:])
print(io.open(D + 'lyrics0106_check.txt', encoding='utf-8').read())
for k in ('owarai', 'jpop'): print('=====', k); print(io.open(D + 'suno_%s_0106j.txt' % k, encoding='utf-8').read())
