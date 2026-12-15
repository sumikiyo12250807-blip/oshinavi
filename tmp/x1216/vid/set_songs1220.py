# -*- coding: utf-8 -*-
# lyrics1220.py の頭（日付の説明〜SONGS）を 12/20(日) の中身に置き換える
import io
p = 'C:/Users/user/oshinavi/tmp/x1216/vid/lyrics1220.py'
s = io.open(p, encoding='utf-8').read()
a = s.index('# 12/17(木)発売のまとめ2本の歌詞')
b = s.index('READ = json.load')
NEW = '''# 12/20(日)発売のまとめ2本の歌詞（tmp/x1215/vid/lyrics1219.py の写し）＝[Intro]→[Verse]→[Pre-Chorus]→[Chorus]→[End]
#   当面は毎日「お笑い」と「J-POP」・J-POP は少ない（10時 4・昼 3）＝アイドルを足す（NMB48・BABY BLOOM）
#   入れない：出演者の欄が公演名のまま（春の四景・まいとえなえの単独らいぶ）・0時の当日券・投票ページ・読みを確かめていない名前（MEME・黎・MiMi）
import io, json, re, sys
D = 'C:/Users/user/oshinavi/tmp/x1216/vid/'
DAY = '2026-12-20'
KANA = {'東京': 'とうきょう', '福岡': 'ふくおか', '兵庫': 'ひょうご', '神奈川': 'かながわ', '栃木': 'とちぎ', '長野': 'ながの',
        '大阪': 'おおさか', '愛知': 'あいち'}
TIME = {'10:00': 'あさ じゅうじ', '11:00': 'じゅういちじ', '12:00': 'おひる じゅうにじ', '22:00': 'よる じゅうじ'}
MAX = 8
# 12/20(日)：お笑いは福岡よしもとお笑いライブ（2月の土日祝）が9本＝その顔ぶれ＋東京・兵庫＝8組
SONGS = {
    'owarai': {
        'rows': ['rows1220_owarai.json'],
        'head': 'じゅうにがつ はつかの はつばいの おわらいの ちけっと いうわよ',
        'lines': [
            ('10:00', 66128, '@@中田カウス@@', '福岡', False, False),
            ('10:00', 66140, '@@笑い飯@@', '福岡', False, False),
            ('10:00', 66121, '@@銀シャリ@@', '福岡', False, True),
            ('10:00', 66134, '@@COWCOW@@', '福岡', False, False),
            ('10:00', 66118, '@@ビスケットブラザーズ@@', '福岡', False, False),
            ('10:00', 64413, '@@ガクテンソク@@', '東京', False, True),
            ('10:00', 60981, '@@神田伯山@@', '兵庫', False, False),
            ('11:00', 66759, '@@あなたとネ@@', '東京', True, False),
        ],
        'pre': ['にちようの あさは ふくおかの よしもと', 'こうえんと げいにんさんの しょうかいも のせてるわ'],
        'chorus': ['うりばまで あんないするのは おしなび',
                   'おしなびで なまえを けんさくしてね',
                   'えっくすの ふぉろーも わすれないでね',
                   'おしなび どっと じぇーぴー なのよ'],
    },
    'jpop': {
        'rows': ['rows1220_jpop.json', 'rows1220_idol_seiyu_anime.json', 'rows1220_owarai.json'],
        'head': 'じゅうにがつ はつかの はつばいの じぇいぽっぷと あいどるの ちけっと いうわね',
        'lines': [
            ('10:00', 54706, '@@クレイジーケンバンド@@', '神奈川', False, False),
            ('10:00', 52397, '@@林部智史@@', '栃木', False, False),
            ('10:00', 61801, '@@斉藤由貴@@', '長野', False, False),
            ('10:00', 66035, '@@NMB48@@', '大阪', False, False),
            ('12:00', 67673, '@@ビードローズ@@', '神奈川', False, False),
            ('22:00', 67565, '@@BABY BLOOM@@', '東京', False, False),
        ],
        'pre': ['よるまで はつばい つづくのよ', 'こうえんと あーてぃすとの しょうかいも のせてるのよ'],
        'chorus': ['うりばまで あんないするのは おしなび',
                   'おしなびで なまえを けんさくしてね',
                   'えっくすの ふぉろーも しといてね',
                   'おしなび どっと じぇーぴー だわよ'],
    },
}
'''
s = s[:a] + NEW.split('import io, json, re, sys\n', 1)[0] + s[s.index('import io, json, re, sys'):s.index('D = ')] + NEW.split("D = 'C:/Users/user/oshinavi/tmp/x1216/vid/'\n", 1)[1] if False else s[:a] + NEW + s[b:]
# 頭の import 行が二重になるのを外す
head_end = s.index(NEW)
s = s[:head_end] + NEW + s[head_end + len(NEW):]
io.open(p, 'w', encoding='utf-8').write(s)
print(s.count('import io, json, re, sys'), s.count('1219'))
