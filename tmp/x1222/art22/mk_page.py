# -*- coding: utf-8 -*-
# 12/22 記事3本の確認ページ（本文＋出典URL）→ artcheck_1222.html（x1221/art21/mk_page.py の形）
import io
A = 'C:/Users/user/oshinavi/tmp/x1222/art22/'
s = io.open('C:/Users/user/oshinavi/tmp/x1119/art19/mk_page.py', encoding='utf-8').read()
s = s.replace("A = 'C:/Users/user/oshinavi/tmp/x1119/art19/'", "A = '%s'" % A)
s = s.replace("ARTS = [('daibakushow', 'DAIBAKUSHOW 2026'), ('asagaya', '阿佐ヶ谷姉妹 ミーツ オーケストラ'), ('plastictree', 'Plastic Tree 年末公演')]",
              "ARTS = [('teranaka', '寺中友将弾き語りツアー2027（12/26 一般先着）'), ('dendo', '中田カウス 漫才のDENDOin三越劇場（12/26 一般発売）'), ('morisakiwin', 'MORISAKI WIN CLASSICS 大阪（12/27 最速先行）')]")
a = s.index('NOTES = ['); b = s.index(']\n', a) + 2
NOTES = io.open(A + 'notes.txt', encoding='utf-8').read().strip().splitlines()
s = s[:a] + 'NOTES = %r\n' % NOTES + s[b:]
s = s.replace('<h1>11/19 の記事3本（11/21・11/22 発売の組）</h1>', '<h1>12/22 の記事3本（12/26・12/27 発売の組）</h1>').replace('artcheck_1119.html', 'artcheck_1222.html')
assert 'artcheck_1222.html' in s and "'teranaka'" in s and '12/22 の記事3本' in s
exec(compile(s, 'mk', 'exec'))
