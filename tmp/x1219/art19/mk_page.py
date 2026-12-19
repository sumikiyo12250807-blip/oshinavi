# -*- coding: utf-8 -*-
# 12/18 記事3本の確認ページ（本文＋出典URL）→ artcheck_1219.html（x1119/art19/mk_page.py の形）
import io
A = 'C:/Users/user/oshinavi/tmp/x1219/art19/'
s = io.open('C:/Users/user/oshinavi/tmp/x1119/art19/mk_page.py', encoding='utf-8').read()
s = s.replace("A = 'C:/Users/user/oshinavi/tmp/x1119/art19/'", "A = '%s'" % A)
s = s.replace("ARTS = [('daibakushow', 'DAIBAKUSHOW 2026'), ('asagaya', '阿佐ヶ谷姉妹 ミーツ オーケストラ'), ('plastictree', 'Plastic Tree 年末公演')]",
              "ARTS = [('lindberg', 'LINDBERG 38th Anniversary Tour（12/20 1次先行）'), ('glenn', 'ザ・グレン・ミラーオーケストラ ジャパン・ツアー2027（12/22 一般発売）'), ('sanpachi', 'サンパチライブ（12/22 一般発売）')]")
a = s.index('NOTES = ['); b = s.index(']\n', a) + 2
NOTES = io.open(A + 'notes.txt', encoding='utf-8').read().strip().splitlines()
s = s[:a] + 'NOTES = %r\n' % NOTES + s[b:]
s = s.replace('<h1>11/19 の記事3本（11/21・11/22 発売の組）</h1>', '<h1>12/19 の記事3本（12/20・12/22 発売の組）</h1>').replace('artcheck_1119.html', 'artcheck_1219.html')
assert 'artcheck_1219.html' in s and "'sanpachi'" in s and '12/19 の記事3本' in s
exec(compile(s, 'mk', 'exec'))
