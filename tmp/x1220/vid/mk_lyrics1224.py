# -*- coding: utf-8 -*-
# 12/24(木)発売のまとめ2本の歌詞＝tmp/x1219/vid/lyrics1223.py を写して、日付・行・セリフを替える
#   お笑い 4組（ダイタク・小林ゆう・立川晴の輔・柳家権太楼 先行）
#   J-POP は少ない＝2組（This is LAST 先行・log you）。アイドルの行は 0時の当日券・投票ページだけ＝入れない
#   入れない：BOØVVY（トリビュートバンドの 0時の予約・読みを確かめていない）・咲方響（読みを確かめていない＝小林ゆう だけ歌う）
#   読みの裏取り（12/20 05:3x）：ダイタク＝だいたく（ザテレビジョン）・立川晴の輔＝たてかわ はれのすけ（ザテレビジョン）
#     ・柳家権太楼＝やなぎや ごんたろう（国会図書館の目録）・This is LAST＝でぃす いず らすと（UtaTen）・log you＝ログ ユー（ナタリー・財経）
import io, json
D = 'C:/Users/user/oshinavi/tmp/x1220/vid/'
R = json.load(io.open(D + 'readings.json', encoding='utf-8'))
R.update({'ダイタク': 'だいたく', '立川晴の輔': 'たてかわ はれのすけ', '柳家権太楼': 'やなぎや ごんたろう',
          'This is LAST': 'でぃす いず らすと', 'log you': 'ろぐ ゆー'})
io.open(D + 'readings.json', 'w', encoding='utf-8').write(json.dumps(R, ensure_ascii=False, indent=1))
s = io.open('C:/Users/user/oshinavi/tmp/x1219/vid/lyrics1223.py', encoding='utf-8').read()
a = s.index('SONGS = {')
b = s.index("READ = json.load")
SONGS = '''SONGS = {
    'owarai': {
        'rows': ['rows1224_owarai.json'],
        'head': 'じゅうにがつ にじゅうよっかの はつばいの おわらいの ちけっと いうわね',
        'lines': [
            ('10:00', 68077, '@@ダイタク@@', '埼玉', False, False),
            ('10:00', 66124, '@@小林ゆう@@', '大阪', False, False),
            ('10:00', 55928, '@@立川晴の輔@@', '東京', False, False),
            ('11:00', 65937, '@@柳家権太楼@@', '東京', True, False),
        ],
        'pre': ['まんざいも らくごも ねたらいぶも あるのよ', 'こうえんと げいにんさんの しょうかいも のせてるわ'],
        'chorus': ['うりばまで あんないするのは おしなび',
                   'おしなびで なまえを けんさくしてね',
                   'えっくすの ふぉろーも おねがいね',
                   'おしなび どっと じぇーぴー なのよ'],
    },
    'jpop': {
        'rows': ['rows1224_jpop.json', 'rows1224_idol_seiyu_anime.json'],
        'head': 'じゅうにがつ にじゅうよっかの はつばいの じぇいぽっぷの ちけっと いうところよ',
        'lines': [
            ('00:00', 2168, '@@This is LAST@@', '北海道', True, False),
            ('18:00', 67730, '@@log you@@', '東京', False, False),
        ],
        'pre': ['ばんども あいどるも いるのよ', 'こうえんと あーてぃすとの しょうかいも のせてるわ'],
        'chorus': ['うりばまで あんないするのは おしなび',
                   'おしなびで なまえを けんさくしてね',
                   'えっくすの ふぉろーも してちょうだい',
                   'おしなび どっと じぇーぴー だわ'],
    },
}
'''
s = s[:a] + SONGS + s[b:]
for x, y in (("tmp/x1219/vid/", "tmp/x1220/vid/"), ("'2026-12-23'", "'2026-12-24'"), ('lyrics1223_check', 'lyrics1224_check'),
             ("'suno_%s_1223j.txt'", "'suno_%s_1224j.txt'"), ("'suno_%s_1223.txt'", "'suno_%s_1224.txt'")):
    assert x in s, x
    s = s.replace(x, y)
io.open(D + 'lyrics1224.py', 'w', encoding='utf-8').write(s)
print('ok')
