# -*- coding: utf-8 -*-
# 11/29 記事3本の確認ページ（本文＋出典URL）→ artcheck_1129.html（x1119/art19/mk_page.py の形・外した This is LAST の出典の段は載せない）
import io, re
A = 'C:/Users/user/oshinavi/tmp/x1129/art29/'
s = io.open('C:/Users/user/oshinavi/tmp/x1119/art19/mk_page.py', encoding='utf-8').read()
s = s.replace("A = 'C:/Users/user/oshinavi/tmp/x1119/art19/'", "A = '%s'" % A)
s = s.replace("ARTS = [('daibakushow', 'DAIBAKUSHOW 2026'), ('asagaya', '阿佐ヶ谷姉妹 ミーツ オーケストラ'), ('plastictree', 'Plastic Tree 年末公演')]",
              "ARTS = [('ngk_feb', 'なんばグランド花月 2月本公演'), ('musiclane', 'Music Lane Festival Okinawa 2027'), ('shimane', '島根スサノオマジック 1〜2月のホームゲーム')]")
s = s.replace("src = io.open(A + 'sources.md', encoding='utf-8').read()",
              "src = io.open(A + 'sources.md', encoding='utf-8').read()\nsrc = re.sub(r'## thisislast\\.md.*?(?=\\n## )', '', src, flags=re.S)\nassert 'thisislast' not in src and 'This is LAST' not in src")
a = s.index('NOTES = ['); b = s.index(']\n', a) + 2
s = s[:a] + '''NOTES = [
    '最初は This is LAST を書いたけれど、目玉の「11/30 12:00 ぴあ抽選先行（福岡）」がぴあにも公式にも無かった（OSHINAVI の登録にだけあった）＝外して、島根スサノオマジックに差し替えたわ。登録の会期・会場・ぴあのリンクは今の Zepp ツアーに直した',
    '独立の確かめ（別の係が、書いた係の材料を見ずに公式・売り場を自分で開き直した）を2回＝1回目 🔴3🟠3🟡3 → 直した／2回目（島根と直した行）🔴0🟠0🟡4 → 直した。「」の引用は全部ページの文字と一致・曜日も全部一致',
    '花月：「1回の申込で1公演」は買う時の条件なので外し、「10枚まで」に「公演により一部例外」を添えた／2/20 は桂文珍・マユリカ・ミキが全回、と登録どおりに／2/13 の2回にマイスイートメモリーズが登録から抜けていた＝足した',
    'Music Lane：11/30 で終わるアーリーバードの料金の行は外した／今回の通常チケットの料金は公式にも e+ にもまだ出ていない＝書いていないわ（ドリンク 700円は書いた）',
    '島根：順位・選手の成績は日が経つと古くなるので外した／席の値段は日によって変わる仕組み＝金額は書かず「画面で確かめてね」に／ハイタッチは公式どおり「対象の席」＋中止の㊟',
]
''' + s[b:]
s = s.replace('<h1>11/19 の記事3本（11/21・11/22 発売の組）</h1>', '<h1>11/29 の記事3本（12/1 発売の組）</h1>').replace('artcheck_1119.html', 'artcheck_1129.html')
assert 'artcheck_1129.html' in s and 'shimane' in s
exec(compile(s, 'mk', 'exec'))
