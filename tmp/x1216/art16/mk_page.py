# -*- coding: utf-8 -*-
# 12/16 記事3本の確認ページ（本文＋出典URL）→ artcheck_1216.html（x1215/art15/mk_page.py の形）
import io
A = 'C:/Users/user/oshinavi/tmp/x1216/art16/'
s = io.open('C:/Users/user/oshinavi/tmp/x1119/art19/mk_page.py', encoding='utf-8').read()
s = s.replace("A = 'C:/Users/user/oshinavi/tmp/x1119/art19/'", "A = '%s'" % A)
s = s.replace("ARTS = [('daibakushow', 'DAIBAKUSHOW 2026'), ('asagaya', '阿佐ヶ谷姉妹 ミーツ オーケストラ'), ('plastictree', 'Plastic Tree 年末公演')]",
              "ARTS = [('fuufu', '『夫婦漫才』大地真央・中村梅雀（12/18 ファミリーマート先行）'), ('oshio', '押尾コータロー 25周年ツアー（12/19 北海道の先行・R9年 1/16 一般発売）'), ('tgk', '東京グランド花月 R9年 2月（12/19 一般発売）')]")
a = s.index('NOTES = ['); b = s.index(']\n', a) + 2
NOTES = io.open(A + 'notes.txt', encoding='utf-8').read().strip().splitlines()
s = s[:a] + 'NOTES = %r\n' % NOTES + s[b:]
s = s.replace('<h1>11/19 の記事3本（11/21・11/22 発売の組）</h1>', '<h1>12/16 の記事3本（12/18・12/19 発売の組）</h1>').replace('artcheck_1119.html', 'artcheck_1216.html')
assert 'artcheck_1216.html' in s and 'tgk' in s and '12/16 の記事3本' in s
exec(compile(s, 'mk', 'exec'))
