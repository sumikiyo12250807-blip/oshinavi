# -*- coding: utf-8 -*-
# 12/3 記事3本の確認ページ（本文＋出典URL）→ artcheck_1203.html（x1202/art02/mk_page.py の写し）
import io
A = 'C:/Users/user/oshinavi/tmp/x1203/art03/'
s = io.open('C:/Users/user/oshinavi/tmp/x1119/art19/mk_page.py', encoding='utf-8').read()
s = s.replace("A = 'C:/Users/user/oshinavi/tmp/x1119/art19/'", "A = '%s'" % A)
s = s.replace("ARTS = [('daibakushow', 'DAIBAKUSHOW 2026'), ('asagaya', '阿佐ヶ谷姉妹 ミーツ オーケストラ'), ('plastictree', 'Plastic Tree 年末公演')]",
              "ARTS = [('shizuru', 'しずる 1月のコントライブと寄席（六本木・沼津・12/5 一般発売）'), ('kimurake', '木村家ファミリーコンサート2027（寝屋川 R9年 3/26・12/5 一般発売）'), ('sollima', 'ジョヴァンニ・ソッリマ 来日公演2027 with 古澤巖（堺 R9年 5/1・12/5 一般販売）')]")
a = s.index('NOTES = ['); b = s.index(']\n', a) + 2
s = s[:a] + '''NOTES = [
    '独立の確かめ（別の係が、書いた係の材料を見ずに公式・売り場を自分で開き直した）＝🔴0🟠2🟡5。「」の引用55か所は全部ページの文字と一致・曜日16か所も一致・登録と売り場と記事の食い違いは0',
    '直したところ＝しずる：1/7・1/8・1/19 の共演に「ほか」を足した（FANY は「／他」）・書き出しを「コントライブと寄席」に／ソッリマ：U-25 の年齢の㊟の行を外した・「シチリアのアルバニア住民に伝わる伝承曲」と会館の言葉どおりに・「だから」を外した・「東京の公演もまだ買えるの」を「東京では R9年 4/29 にも公演があるの」に',
    '残したところ＝しずるの「1公演・10枚まで」（枚数の上限は書いてよい決まり）',
    '書かなかったところ＝しずる単独ライブ「面白い金」（FANY で予定数終了）・鳥羽一郎／山川豊／木村徹二 千葉 東金 R9年 3/5（売り場のページが見つからない）',
]
''' + s[b:]
s = s.replace('<h1>11/19 の記事3本（11/21・11/22 発売の組）</h1>', '<h1>12/3 の記事3本（12/5 発売の組）</h1>').replace('artcheck_1119.html', 'artcheck_1203.html')
assert 'artcheck_1203.html' in s and 'shizuru' in s and '12/3 の記事3本' in s
exec(compile(s, 'mk', 'exec'))
