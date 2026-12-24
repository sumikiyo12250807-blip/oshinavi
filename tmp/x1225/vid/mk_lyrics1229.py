# -*- coding: utf-8 -*-
# 12/29(火)発売のまとめ2本の歌詞＝tmp/x1223/vid/lyrics1228.py を写して日付・行を替える → お話の行を足す
#   お笑い「こたつの海」／J-POP・アイドル「忘れもの駅の、歌う小鳥」
#   12/24 の決まり：前奏の札なし・お話は2行・Bメロ2行・サビ3行・「えっくすの ふぉろー」は入れない・漫才や落語の場面は封印
#   読みは readings_check1229.md で確かめた分だけ readings.json に入れる（引数 --add 名前=よみ …）
import io, json, os, re, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
S, D = 'tmp/x1223/vid/', 'tmp/x1225/vid/'
R = json.load(io.open(D + 'readings.json', encoding='utf-8'))
for a in sys.argv[1:]:
    k, v = a.split('=')
    R[k] = v
json.dump(R, io.open(D + 'readings.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
s = io.open(S + 'lyrics1228.py', encoding='utf-8').read()
for x, y in (('tmp/x1223/vid/', D), ("'2026-12-28'", "'2026-12-29'"), ('lyrics1228_check', 'lyrics1229_check'),
             ("'suno_%s_1228j.txt'", "'suno_%s_1229j.txt'"), ("'suno_%s_1228.txt'", "'suno_%s_1229.txt'"),
             ("out = ['[Intro: short, 4 bars]', '', '[Verse]', s['head'], '']", "out = ['[Verse]', s['story'][0], s['head'], '']"),
             ("out += ['', '[Pre-Chorus]'] + s['pre']", "out += ['', '[Pre-Chorus]', s['story'][1]] + s['pre']"),
             ("'10:00': 'あさ じゅうじ',", "'10:00': 'あさ じゅうじ', '19:00': 'よる しちじ',")):
    assert x in s, x
    s = s.replace(x, y)
a, b = s.index('SONGS = {'), s.index('READ = json.load')
s = s[:a] + r'''SONGS = {
    'owarai': {
        'rows': ['rows1229_owarai.json'],
        'story': ['こたつに もぐったら なみの おとがして みかんの ふねが うかんでたの',
                  'ららちゃんが のびを したら おおなみ どっぱん'],
        'head': 'じゅうにがつ にじゅうくにちの はつばいの おわらいの ちけっと いうわよ',
        'lines': [
            ('10:00', 69355, '@@金属バット@@', '大阪', False, False),
            ('10:00', 70378, '@@三遊亭兼好@@', '東京', False, False),
            ('10:00', 70755, '@@大王@@と @@空前メテオ@@', '東京', False, False),
            ('10:00', 70756, '@@ミカボ@@と @@めぞん@@', '東京', False, False),
            ('19:00', 71021, '@@ミックストマトジュース@@', '東京', False, False),
        ],
        'pre': ['こうえんと げいにんさんの しょうかいも のせてるわ'],
        'chorus': ['うりばまで あんないするのは おしなび', 'おしなびで なまえを けんさくしてね', 'おしなび どっと じぇーぴー なのね'],
    },
    'jpop': {
        'rows': ['rows1229_jpop.json', 'rows1229_idol_seiyu_anime.json', 'rows1229_owarai.json'],
        'story': ['まよなかの えきの わすれもの うたう ことりが ねむってたの',
                  'まどから まどへ とどけたら さいごの いちわは わたしの うた'],
        'head': 'じゅうにがつ にじゅうくにちの はつばいの じぇいぽっぷと あいどるの ちけっと いうわね',
        'lines': [
            ('11:00', 38721, '@@ザ・クロマニヨンズ@@', '新潟', True, False),
            ('12:00', 71544, '@@NMB48@@', '大阪', True, False),
            ('19:00', 65682, '@@Appare!@@', '東京', False, False),
            ('20:00', 58922, '@@スプスラッシュ@@', '東京', False, False),
            ('22:00', 71208, '@@PSYCHOデリック@@', '東京', False, False),
            ('22:30', 70722, "@@Darli'a@@", '愛知', False, False),
        ],
        'pre': ['こうえんと あーてぃすとの しょうかいも のせてるわ'],
        'chorus': ['うりばまで あんないするのは おしなび', 'おしなびで なまえを けんさくしてね', 'おしなび どっと じぇーぴー なのよ'],
    },
}
''' + s[b:]
s = re.sub(r'^# 12/28.*$', '# 12/29(火)発売のまとめ2本の歌詞（mk_lyrics1229.py で写した）', s, count=1, flags=re.M)
io.open(D + 'lyrics1229.py', 'w', encoding='utf-8').write(s)
r = subprocess.run([sys.executable, '-X', 'utf8', D + 'lyrics1229.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
print(r.stdout, r.stderr[-1500:])
print(io.open(D + 'lyrics1229_check.txt', encoding='utf-8').read())
for k in ('owarai', 'jpop'):
    print('=====', k); print(io.open(D + 'suno_%s_1229j.txt' % k, encoding='utf-8').read())
