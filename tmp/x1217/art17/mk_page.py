# -*- coding: utf-8 -*-
# 12/17 記事3本の確認ページ（本文＋出典URL）→ artcheck_1217.html（x1216/art16/mk_page.py の形）
import io
A = 'C:/Users/user/oshinavi/tmp/x1217/art17/'
s = io.open('C:/Users/user/oshinavi/tmp/x1119/art19/mk_page.py', encoding='utf-8').read()
s = s.replace("A = 'C:/Users/user/oshinavi/tmp/x1119/art19/'", "A = '%s'" % A)
s = s.replace("ARTS = [('daibakushow', 'DAIBAKUSHOW 2026'), ('asagaya', '阿佐ヶ谷姉妹 ミーツ オーケストラ'), ('plastictree', 'Plastic Tree 年末公演')]",
              "ARTS = [('sugiyama', '杉山清貴 acoustic solo tour 2027（12/19 一般発売）'), ('heesey', 'HEESEY TOUR 2027（12/19 一般発売）'), ('shogi', '将棋界の一番長い日 静岡の催し（12/21 抽選受付）')]")
a = s.index('NOTES = ['); b = s.index(']\n', a) + 2
NOTES = io.open(A + 'notes.txt', encoding='utf-8').read().strip().splitlines()
s = s[:a] + 'NOTES = %r\n' % NOTES + s[b:]
s = s.replace('<h1>11/19 の記事3本（11/21・11/22 発売の組）</h1>', '<h1>12/17 の記事3本（12/19・12/21 発売の組）</h1>').replace('artcheck_1119.html', 'artcheck_1217.html')
assert 'artcheck_1217.html' in s and 'shogi' in s and '12/17 の記事3本' in s
exec(compile(s, 'mk', 'exec'))
