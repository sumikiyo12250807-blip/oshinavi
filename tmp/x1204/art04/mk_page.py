# -*- coding: utf-8 -*-
# 12/4 記事3本の確認ページ（本文＋出典URL）→ artcheck_1204.html（x1203/art03/mk_page.py の写し）
import io
A = 'C:/Users/user/oshinavi/tmp/x1204/art04/'
s = io.open('C:/Users/user/oshinavi/tmp/x1119/art19/mk_page.py', encoding='utf-8').read()
s = s.replace("A = 'C:/Users/user/oshinavi/tmp/x1119/art19/'", "A = '%s'" % A)
s = s.replace("ARTS = [('daibakushow', 'DAIBAKUSHOW 2026'), ('asagaya', '阿佐ヶ谷姉妹 ミーツ オーケストラ'), ('plastictree', 'Plastic Tree 年末公演')]",
              "ARTS = [('tmr', 'T.M.Revolution（金沢 R9年 1/16・1/17・12/5 一般発売）'), ('oginome', '荻野目洋子（上尾 R9年 3/20・12/6 一般発売）'), ('siena', 'シエナ・ウインド・オーケストラ ジブリとディズニー（東京・神戸・愛知 R9年 5月・12/5 一般発売）')]")
a = s.index('NOTES = ['); b = s.index(']\n', a) + 2
s = s[:a] + '''NOTES = [
    '独立の確かめ（別の係が、書いた係の材料を見ずに公式・売り場を自分で開き直した）＝🔴2🟠2🟡5。開場開演・料金・e+ の発売と締切・引用・曜日は合っていた・登録と売り場と記事の食い違いは0',
    '直したところ＝T.M.R.：「土曜がCLOUD NINE・日曜がJoker Type 2」を「1日目・2日目」に（神奈川・宮城は平日）・神奈川と愛知を「回ってきた」を「回る長いツアー」に（まだこれから）・締めの「土曜は雲の上」も「1日目は雲の上」に',
    '直したところ＝荻野目洋子：愛知の料金とドリンク代を外した（出どころが見つからない）・沼津の紹介文の引用を「沼津市のお知らせ」「沼津の紹介には」とことわり、上尾の中身のように読める結びを外した・ビルボードの公演名の記号をページどおりに・バンドの顔ぶれは「案内されていた」に／シエナ：「一部違うそうよ」を「一部違うの」に',
    '書かなかったところ＝荻野目洋子 石川 12/20（e+ で予定枚数終了）',
]
''' + s[b:]
s = s.replace('<h1>11/19 の記事3本（11/21・11/22 発売の組）</h1>', '<h1>12/4 の記事3本（12/5・12/6 発売の組）</h1>').replace('artcheck_1119.html', 'artcheck_1204.html')
assert 'artcheck_1204.html' in s and 'oginome' in s and '12/4 の記事3本' in s
exec(compile(s, 'mk', 'exec'))
