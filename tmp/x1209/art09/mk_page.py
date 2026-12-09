# -*- coding: utf-8 -*-
# 12/9 記事3本の確認ページ（本文＋出典URL）→ artcheck_1209.html（x1207/art07/mk_page.py の形）
import io
A = 'C:/Users/user/oshinavi/tmp/x1209/art09/'
s = io.open('C:/Users/user/oshinavi/tmp/x1119/art19/mk_page.py', encoding='utf-8').read()
s = s.replace("A = 'C:/Users/user/oshinavi/tmp/x1119/art19/'", "A = '%s'" % A)
s = s.replace("ARTS = [('daibakushow', 'DAIBAKUSHOW 2026'), ('asagaya', '阿佐ヶ谷姉妹 ミーツ オーケストラ'), ('plastictree', 'Plastic Tree 年末公演')]",
              "ARTS = [('mitorizu', '見取り図寄席in長崎（R9年 1/10・12/13 一般発売）'), ('yomikyo', '読響 高崎公演 広上淳一×服部百音（R9年 3/25・12/11 一般発売）'), ('utagokoro', '歌心りえ Sing Out Loud（御園座 R9年 2/13・12/10／埼玉 R9年 4/24・12/11）')]")
a = s.index('NOTES = ['); b = s.index(']\n', a) + 2
NOTES = ['独立ファクトチェック 🔴1（見取り図の盆踊りの記事の出どころ＝デイリースポーツでなく Lmaga.jp）・🟠1（歌心りえ「受付中」を外した）・🟡4 を直した',
         '引用は3本とも元のページの文字と一致・曜日は暦で確かめた']
s = s[:a] + 'NOTES = %r\n' % NOTES + s[b:]
s = s.replace('<h1>11/19 の記事3本（11/21・11/22 発売の組）</h1>', '<h1>12/9 の記事3本（12/10・12/11・12/13 発売の組）</h1>').replace('artcheck_1119.html', 'artcheck_1209.html')
assert 'artcheck_1209.html' in s and 'mitorizu' in s and '12/9 の記事3本' in s
exec(compile(s, 'mk', 'exec'))
