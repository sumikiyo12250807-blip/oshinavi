# -*- coding: utf-8 -*-
# 12/20 記事3本の確認ページ（本文＋出典URL）→ artcheck_1220.html（x1219/art19/mk_page.py の形）
import io
A = 'C:/Users/user/oshinavi/tmp/x1220/art20/'
s = io.open('C:/Users/user/oshinavi/tmp/x1119/art19/mk_page.py', encoding='utf-8').read()
s = s.replace("A = 'C:/Users/user/oshinavi/tmp/x1119/art19/'", "A = '%s'" % A)
s = s.replace("ARTS = [('daibakushow', 'DAIBAKUSHOW 2026'), ('asagaya', '阿佐ヶ谷姉妹 ミーツ オーケストラ'), ('plastictree', 'Plastic Tree 年末公演')]",
              "ARTS = [('choconne', 'チョコンヌ スペシャルライブ（12/23 抽選受付）'), ('ishida', 'NON STYLE石田ピンネタライブ MOGAKI（12/23 一般発売）'), ('miyama', '三山ひろしコンサート2027（12/24 一般発売）')]")
a = s.index('NOTES = ['); b = s.index(']\n', a) + 2
NOTES = io.open(A + 'notes.txt', encoding='utf-8').read().strip().splitlines()
s = s[:a] + 'NOTES = %r\n' % NOTES + s[b:]
s = s.replace('<h1>11/19 の記事3本（11/21・11/22 発売の組）</h1>', '<h1>12/20 の記事3本（12/23・12/24 発売の組）</h1>').replace('artcheck_1119.html', 'artcheck_1220.html')
assert 'artcheck_1220.html' in s and "'miyama'" in s and '12/20 の記事3本' in s
exec(compile(s, 'mk', 'exec'))
