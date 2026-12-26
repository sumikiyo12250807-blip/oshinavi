# -*- coding: utf-8 -*-
# 12/26 記事3本の dump・頼み書き・check・独立チェックの頼み書きを 12/25 から写す
import io, re
R = 'C:/Users/user/oshinavi/tmp/'
O, N = R + 'x1225/art25/', R + 'x1226/art26/'
rd = lambda p: io.open(p, encoding='utf-8').read()
def wr(n, s):
    assert 'x1225' not in s, n
    io.open(N + n, 'w', encoding='utf-8').write(s)
mv = lambda s: s.replace('x1225\\art25', 'x1226\\art26').replace('x1225/art25', 'x1226/art26').replace('12/25 記事3本', '12/26 記事3本')
d = mv(rd(O + 'dump.py')); a = d.index('KEYS = '); b = d.index('\n', a)
d = d[:a] + "KEYS = {'grandprincess': r'GRAND PRINCESS', 'ayame18': r'あやめ十八番', 'festvainqueur': r'FEST VAINQUEUR'}" + d[b:]
wr('dump.py', d)
exec(compile(d, 'dump', 'exec'))
s = mv(rd(O + 'brief.md')); i = s.index('## 3本'); j = s.index('- 読み違えそうな')
s = s[:i] + r'''## 3本（出力は C:\Users\user\oshinavi\tmp\x1226\art26\<slug>.md）
1. grandprincess.md ＝東京女子プロレス「GRAND PRINCESS '27」（正式名・主催は公式で確かめる）R9年 3/21・東京 EBARA WAVEアリーナおおた（peek.txt の 71246）。今回の発売＝12/27(日) 10:00 のチケットペイの一般発売（〜3/19 23:59）。どんな大会か（公式の言葉・発表済みの対戦カードや出場選手・企画があれば）・開場開演・席ごとの料金を公式とチケットペイで確かめる。選手の経歴・勝敗の年譜は書かない。対戦カードが未発表ならそのことは書かず、分かっている中身だけで書く。
2. ayame18.md ＝あやめ十八番「浮寝鳥」R9年 3/4〜3/9・東京 座・高円寺１（peek.txt の 64888）。今回の発売＝12/27(日) の一般発売（時刻・受付先・締切は劇団の公式と CoRich で確かめる）。物語・見どころ・出演・公演ごとの日時・上演時間・料金を公式で確かめる。先行があれば短く。スタッフの羅列はしない。結末に触れない。
3. festvainqueur.md ＝FEST VAINQUEUR の「FEST VAINQUEUR presents 2026 3MAN …」（正式名は公式で確かめる）（peek.txt に FEST VAINQUEUR のカードが何枚かある・12/30 12:00 発売の枠が今回の中心・イープラス）。どの会場・日が 12/30 の発売か、対バンの顔ぶれ、企画の趣旨、開場開演・料金・ドリンク代・締切を公式とイープラスで確かめる。ほかの会場はいま買えるかを売り場で確かめて短く、売り切れと終わった公演は書かない。バンドの経歴は書かない。
''' + s[j:]
s = s.replace('「麻倉もも（あさくら もも）」「島谷美賀子（読みは確かめる）」', '「浮寝鳥（読みは確かめる）」「荒井優希（読みは確かめる）」')
assert '麻倉' not in s
wr('brief.md', s)
c = mv(rd(O + 'check.py')); SL = "('grandprincess', 'ayame18', 'festvainqueur')"
c = c.replace("('asakuramomo', 'dondecolte', 'kimiuso')", SL); assert SL in c
wr('check.py', c)
f = mv(rd(O + 'fc_brief.md')).replace('# 12/25', '# 12/26').replace('art24 の中だけ', 'art26 の中だけ')
i = f.index('## 見るもの'); j = f.index('## やり方')
f = f[:i] + r'''## 見るもの
- C:\Users\user\oshinavi\tmp\x1226\art26\grandprincess.md（東京女子プロレス GRAND PRINCESS '27・R9年 3/21・一般発売 12/27(日) 10:00＝チケットペイ・席と料金・出場選手と対戦カード）
- C:\Users\user\oshinavi\tmp\x1226\art26\ayame18.md（あやめ十八番「浮寝鳥」・座・高円寺１ R9年 3/4〜3/9・一般発売 12/27(日)・出演・日程・料金）
- C:\Users\user\oshinavi\tmp\x1226\art26\festvainqueur.md（FEST VAINQUEUR の3マン・一般発売 12/30(水) 12:00＝イープラス・会場ごとの対バンと日程）

''' + f[j:]
f = f.replace('麻倉もも・ドンデコルテのほかの会場の日程（取り違え・抜け）', 'FEST VAINQUEUR の会場ごとの日程と対バン（取り違え・抜け）')
assert '麻倉' not in f
wr('fc_brief.md', f)
print(rd(N + 'peek.txt'))
