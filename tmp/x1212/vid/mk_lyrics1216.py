# -*- coding: utf-8 -*-
# 12/16(水)発売のまとめ2本の歌詞＝tmp/x1211/vid/lyrics1215.py を写して、日付・行・時刻の読みを替える
#  入れない：NMB48（劇場公演の生誕祭・札はお笑い）・IKENOBOYS（いけばなの体験）・特撰落語会（出演者の欄が公演名のまま）
#            J-POP は8組を超える分（THEカルテット・ブルボンズ・原田真二・由紀さおり 安田祥子・Gakushi）・アイドルは足さない（J-POP が足りている）
import io, re
S = 'C:/Users/user/oshinavi/tmp/x1211/vid/lyrics1215.py'
P = 'C:/Users/user/oshinavi/tmp/x1212/vid/lyrics1216.py'
s = io.open(S, encoding='utf-8').read()
s = s.replace('tmp/x1211/vid/', 'tmp/x1212/vid/').replace("'2026-12-15'", "'2026-12-16'")
s = s.replace('rows1215_', 'rows1216_').replace('lyrics1215_check', 'lyrics1216_check').replace('_1215j.txt', '_1216j.txt').replace('_1215.txt', '_1216.txt')
s = s.replace('12/15(火)', '12/16(水)')
s = re.sub(r"KANA = \{.*?\}\n", "KANA = {'東京': 'とうきょう', '大阪': 'おおさか', '神奈川': 'かながわ', '千葉': 'ちば', '北海道': 'ほっかいどう', '岡山': 'おかやま', '埼玉': 'さいたま'}\n", s, flags=re.S)
s = re.sub(r"TIME = \{.*?\}\n", "TIME = {'10:00': 'あさ じゅうじ', '11:00': 'じゅういちじ', '18:00': 'ゆうがた ろくじ'}\n", s, flags=re.S)
a = s.index("        'lines': [")
b = s.index("        ],", a)
s = s[:a] + """        'lines': [
            ('10:00', 65058, '@@もりやすバンバンビガロ@@', '東京', False, False),
            ('10:00', 53785, '@@三遊亭円丈@@', '神奈川', False, False),
            ('10:00', 60332, '@@古今亭菊之丞@@', '東京', False, False),
            ('10:00', 65043, '@@空気階段@@', '東京', False, False),
            ('10:00', 65740, '@@見取り図リリー@@', '大阪', False, False),
            ('10:00', 66092, '@@豪快キャプテン@@', '大阪', False, False),
            ('11:00', 64150, '@@ザ・ニュースペーパー@@', '東京', True, False),
            ('11:00', 66124, '@@小林ゆう@@', '大阪', True, False),
""" + s[b:]
s = s.replace("'head': 'じゅうにがつ じゅうごにちの はつばいの おわらいと らくごの ちけっと いうわよ'", "'head': 'じゅうにがつ じゅうろくにちの はつばいの おわらいと らくごの ちけっと いうわよ'")
a = s.index("        'lines': [", b + 200)
b2 = s.index("        ],", a)
s = s[:a] + """        'lines': [
            ('10:00', 61807, '@@松平健@@', '岡山', False, False),
            ('10:00', 61811, '@@森友嵐士@@', '岡山', False, False),
            ('10:00', 61363, '@@麻倉もも@@', '千葉', True, False),
            ('11:00', 65932, '@@THE COLLECTORS@@', '北海道', True, False),
            ('11:00', 65438, '@@南こうせつ@@', '千葉', True, False),
            ('11:00', 61354, '@@堀内孝雄@@', '神奈川', True, False),
            ('11:00', 45421, '@@辛島美登里@@', '埼玉', False, True),
            ('18:00', 61754, '@@新しい学校のリーダーズ@@', '東京', True, False),
""" + s[b2:]
s = s.replace("'head': 'じゅうにがつ じゅうごにちの はつばいの じぇいぽっぷと あいどるの ちけっと いうわね'", "'head': 'じゅうにがつ じゅうろくにちの はつばいの じぇいぽっぷの ちけっと いうわね'")
assert 'じゅうごにち' not in s and '1215' not in s, '写し残し'
io.open(P, 'w', encoding='utf-8').write(s)
print('ok')
