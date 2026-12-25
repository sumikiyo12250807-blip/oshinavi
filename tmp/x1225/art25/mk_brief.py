# -*- coding: utf-8 -*-
# 12/25 記事3本の頼み書き・dump・check・独立チェックの頼み書きを 12/24 から写す（3本の節だけ今日のもの）
import io
R = 'C:/Users/user/oshinavi/tmp/'
O, N = R + 'x1224/art24/', R + 'x1225/art25/'
rd = lambda p: io.open(p, encoding='utf-8').read()
def wr(p, s):
    assert 'x1224' not in s, p
    io.open(p, 'w', encoding='utf-8').write(s)
def mv(s):
    return s.replace('x1224\\art24', 'x1225\\art25').replace('x1224/art24', 'x1225/art25').replace('12/24 記事3本', '12/25 記事3本')
s = mv(rd(O + 'brief.md'))
i = s.index('## 3本'); j = s.index('- 読み違えそうな')
three = r'''## 3本（出力は C:\Users\user\oshinavi\tmp\x1225\art25\<slug>.md）
1. asakuramomo.md ＝麻倉ももの全国ツアー（正式なツアー名は公式で確かめる）。peek.txt の 45255。記事の中心は今回の発売＝12/26(土) 10:00 のイープラスの先着一般発売（千葉 R9年 5/1・千葉県文化会館 大ホール）。🚨peek.txt の 61363＝ぴあにも同じ千葉があり 12/26 10:00 一般発売・出演に柳澤寿男と RENAISSANCE CLASSICS ORCHESTRA の名前がある＝オーケストラとの別企画なのか、ツアーの1公演なのかを公式で必ず確かめ、記事の②と書き方を合わせる（ぴあの公演ページも見る）。この千葉がどういう公演か（追加公演・ツアーの締めくくりなど、公式に書いてあれば）・会場・開場開演・料金・締切を公式とイープラスで確かめる。ツアーの趣旨・本人の言葉・アルバムなど公式にある楽しい中身を。ほかの会場（愛知・大阪・宮城・東京）は公式で確かめて短く、いま買えるかどうかはイープラスで確かめて、売り切れは書かない。ユニットの活動や経歴は書かない。
2. dondecolte.md ＝ドンデコルテの全国ツアー2027「まん才日本どんでばなし」（正式名は公式で確かめる）。peek.txt の 71691（仙台＝日立システムズホール仙台 シアターホール・R9年 4/30）。今回の発売＝12/30(水) 10:00 の FANY チケットの一般発売（締切は売り場で）。副題「爆笑！ずんだ山の女郎蜘蛛」が会場ごとに違うのか、ツアーのほかの会場と日程・それぞれの発売日を FANY・所属の公式で確かめる（OSHINAVI に無い会場があれば報告に）。会場・開場開演・料金・企画の中身。経歴・受賞・賞レースの成績は書かない。
3. kimiuso.md ＝「四月は君の嘘コンサート」（正式名は公式で確かめる・島谷美賀子／黒岩航紀）R9年 4/30・東京 浜離宮朝日ホール（peek.txt の 55480）。今回の発売＝1/4 12:00 のイープラスの先着一般発売（2027年1月4日＝R9年 1/4）。主催・公式・イープラスで会場・開場開演・料金・出演・曲目・公演の中身（作品のどの曲を弾くのか・トークや朗読の有無など、書いてあれば）を確かめる。締切前の座席選択先行（〜1/3）は「先行は条件があるから申し込む前に確かめてね」の形で短く。作品の説明は公式サイトの言葉で短く。結末に触れない。出演者の経歴・受賞は書かない。
'''
s = s[:i] + three + s[j:]
s = s.replace('「浅井健一（あさい けんいち）」「天津（てんしん）」', '「麻倉もも（あさくら もも）」「島谷美賀子（読みは確かめる）」')
wr(N + 'brief.md', s)
d = mv(rd(O + 'dump.py')); a = d.index('KEYS = '); b = d.index('\n', a)
d = d[:a] + "KEYS = {'asakuramomo': r'麻倉もも', 'dondecolte': r'まん才日本どんでばなし', 'kimiuso': r'四月は君の嘘'}" + d[b:]
wr(N + 'dump.py', d.replace("e.get('genre') != 'new' and ", ''))
SL = "('asakuramomo', 'dondecolte', 'kimiuso')"
c = mv(rd(O + 'check.py')).replace("('asaikenichi', 'kinzokubat', 'tenshin')", SL); assert SL in c
wr(N + 'check.py', c)
f = mv(rd(O + 'fc_brief.md')).replace('# 12/24', '# 12/25')
i = f.index('## 見るもの'); j = f.index('## やり方')
f = f[:i] + r'''## 見るもの
- C:\Users\user\oshinavi\tmp\x1225\art25\asakuramomo.md（麻倉ももの全国ツアー・千葉 R9年 5/1・先着一般発売 12/26(土)＝イープラス・ほかの会場の書き方と売り切れ）
- C:\Users\user\oshinavi\tmp\x1225\art25\dondecolte.md（ドンデコルテ全国ツアー2027・仙台 R9年 4/30・一般発売 12/30(水)＝FANY チケット・ほかの会場）
- C:\Users\user\oshinavi\tmp\x1225\art25\kimiuso.md（四月は君の嘘コンサート・東京 浜離宮朝日ホール R9年 4/30・先着一般発売 R9年 1/4＝イープラス・曲目）

''' + f[j:]
f = f.replace('浅井健一のほかの会場の日程（終わった公演を書いていないか・冬のツアーと春のツアーを取り違えていないか）', '麻倉もも・ドンデコルテのほかの会場の日程（取り違え・抜け）')
assert '浅井' not in f
wr(N + 'fc_brief.md', f)
g = rd(O + 'rm_fc_raw.py')
print('ok', len(s)); print(g)
exec(compile(d.replace("e.get('genre') != 'new' and ", ''), 'dump', 'exec'))
