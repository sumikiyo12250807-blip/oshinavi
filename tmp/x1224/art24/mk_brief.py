# -*- coding: utf-8 -*-
# 12/24 記事3本の頼み書き＝きのう（x1223/art23/brief.md）の写しで、3本の節と置き場だけ今日に。check.py も写す
import io
R = 'C:/Users/user/oshinavi/tmp/'
s = io.open(R + 'x1223/art23/brief.md', encoding='utf-8').read()
i = s.index('## 3本'); j = s.index('- 読み違えそうな')
three = r'''## 3本（出力は C:\Users\user\oshinavi\tmp\x1224\art24\<slug>.md）
1. asaikenichi.md ＝浅井健一の全国ツアー（正式なツアー名は公式で確かめる）。peek.txt の 39383（e+）・4435・51557（ぴあ）・45867・39868・59895・59896・69932 を見る。記事の中心は今回の発売＝12/25(金) のイープラスの先着一般発売（大阪 R9年 2/20 の2回＝15:30 と 18:30、長崎 R9年 2/23）＝この大阪・長崎の公演がどのツアーに入るか（春の全国ツアーとは別の企画か）・会場・開場開演・料金・発売時刻と締切を公式とイープラスで確かめる。ツアー全体の趣旨・本人の言葉・バンドの顔ぶれ（公式に書いてあれば）を短く。ほかの公演は「ほかにも◯月に◯◯などを回る」程度に（全部は並べない・終わった公演は書かない）。ACIDMAN との対バン（69932）や冬の日本海シリーズはこの記事に入れない。経歴・バンドの年譜は書かない。
2. kinzokubat.md ＝金属バットの「金属バットの声流電刹ライブ2027」（正式名は公式で確かめる）R9年 3/8・大阪 COOL JAPAN PARK OSAKA TTホール（peek.txt の 69355）。今回の発売＝12/29(火) 10:00 の FANY チケットの一般発売（締切は売り場で）。FANY・所属の公式で会場・開場開演・料金・配信の有無・企画の中身（「声流電刹」が何か・前にもやった企画か、公式に書いてあれば）を確かめる。ほかのトークライブ・寄席はこの記事に入れない。経歴・受賞の年譜は書かない。
3. tenshin.md ＝天津と藤崎マーケットの「天津ロード〜ちょうど6年前に〜」（正式名は公式で確かめる）R9年 3/21・岩手 盛岡劇場 メインホール（peek.txt の 70149）。今回の発売＝12/27(日) 10:00 の FANY チケットの一般発売（締切は売り場で）。FANY・所属の公式で会場・開場開演・料金・企画の中身（「天津ロード」が何か・「ちょうど6年前に」の意味・前にもやった企画か、公式に書いてあれば）を確かめる。経歴・受賞の年譜は書かない。
'''
s = s[:i] + three + s[j:]
s = s.replace('12/23 記事3本', '12/24 記事3本').replace('x1223\\art23', 'x1224\\art24')
s = s.replace('「間寛平（はざま かんぺい）」「福山潤（ふくやま じゅん）」', '「浅井健一（あさい けんいち）」「天津（てんしん）」')
assert 'x1223' not in s
io.open(R + 'x1224/art24/brief.md', 'w', encoding='utf-8').write(s)
c = io.open(R + 'x1223/art23/check.py', encoding='utf-8').read()
c = c.replace(r'tmp\x1223\art23', r'tmp\x1224\art24').replace("('fukuyamaaoi', 'kanpei', 'doublehigashi')", "('asaikenichi', 'kinzokubat', 'tenshin')")
assert 'x1223' not in c and 'tenshin' in c
io.open(R + 'x1224/art24/check.py', 'w', encoding='utf-8').write(c)
print('ok', len(s))
