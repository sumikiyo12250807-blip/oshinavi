# -*- coding: utf-8 -*-
# 12/2 記事3本の確認ページ（本文＋出典URL）→ artcheck_1202.html（x1201/art01/mk_page.py の写し）
import io
A = 'C:/Users/user/oshinavi/tmp/x1202/art02/'
s = io.open('C:/Users/user/oshinavi/tmp/x1119/art19/mk_page.py', encoding='utf-8').read()
s = s.replace("A = 'C:/Users/user/oshinavi/tmp/x1119/art19/'", "A = '%s'" % A)
s = s.replace("ARTS = [('daibakushow', 'DAIBAKUSHOW 2026'), ('asagaya', '阿佐ヶ谷姉妹 ミーツ オーケストラ'), ('plastictree', 'Plastic Tree 年末公演')]",
              "ARTS = [('tendouyoshimi', '天童よしみ55周年コンサートツアー（千葉 R9年 3/22・12/5 一般発売）'), ('nakamurakaho', '中村佳穂 presents「POMERIA」（大阪 R9年 1/23・12/5 先着一般発売）'), ('yamasato140', '山里亮太の140 広島公演（R9年 1/16・12/5 一般発売）')]")
a = s.index('NOTES = ['); b = s.index(']\n', a) + 2
s = s[:a] + '''NOTES = [
    '独立の確かめ（別の係が、書いた係の材料を見ずに公式・売り場を自分で開き直した）＝🔴0🟠3🟡3。「」の引用51か所は全部ページの文字と一致・曜日と祝日（R9年 3/22 は振替休日）も一致・登録と売り場と記事の食い違いは0',
    '直したところ＝山里亮太：FANY の「座席はコンピュータで自動」の1行を外した・「1人4枚まで／予定枚数に達し次第」はぴあの話に読めたので FANY の行のすぐ後ろの㊟へ／中村佳穂：「整理番号順の入場」を外して、見えにくい席の注意だけ残した',
    '残したところ＝「1人4枚まで」（枚数の上限は書いてよい決まり）／天童よしみのツアー名は千葉の会館のお知らせの書き方（公式・八尾は「天童よしみコンサートツアー 55周年記念 ～…～」）',
    'あわせて直した登録＝天童よしみ 千葉・山里亮太の140 広島/新潟 がぴあと e+/FANY で2枚ずつ＝1枚にまとめた（同じ見張りで全体の 504組も）',
    '登録に無い公演（このあと売り場で確かめて足す）＝山里亮太の140 宮城 R9年 2/7 多賀城（12/5 10:00）・天童よしみ 12/20 和泉 弥生の風ホール',
]
''' + s[b:]
s = s.replace('<h1>11/19 の記事3本（11/21・11/22 発売の組）</h1>', '<h1>12/2 の記事3本（12/5 発売の組）</h1>').replace('artcheck_1119.html', 'artcheck_1202.html')
assert 'artcheck_1202.html' in s and 'tendouyoshimi' in s and '12/2 の記事3本' in s
exec(compile(s, 'mk', 'exec'))
