# -*- coding: utf-8 -*-
# 12/15 記事3本の確認ページ（本文＋出典URL）→ artcheck_1215.html（x1214/art14/mk_page.py の形）
import io
A = 'C:/Users/user/oshinavi/tmp/x1215/art15/'
s = io.open('C:/Users/user/oshinavi/tmp/x1119/art19/mk_page.py', encoding='utf-8').read()
s = s.replace("A = 'C:/Users/user/oshinavi/tmp/x1119/art19/'", "A = '%s'" % A)
s = s.replace("ARTS = [('daibakushow', 'DAIBAKUSHOW 2026'), ('asagaya', '阿佐ヶ谷姉妹 ミーツ オーケストラ'), ('plastictree', 'Plastic Tree 年末公演')]",
              "ARTS = [('orange', 'ORANGE RANGE 結成25周年ホールツアー（12/19 一般発売）'), ('ulfuls', 'ウルフルズ 全国ツアー（12/19 一般発売）'), ('sanninbanashi', '春蝶・吉弥と一之輔 三人噺 2027（R9年 3/31・12/19 一般発売）')]")
a = s.index('NOTES = ['); b = s.index(']\n', a) + 2
NOTES = io.open(A + 'notes.txt', encoding='utf-8').read().strip().splitlines()
s = s[:a] + 'NOTES = %r\n' % NOTES + s[b:]
s = s.replace('<h1>11/19 の記事3本（11/21・11/22 発売の組）</h1>', '<h1>12/15 の記事3本（12/19 発売の組）</h1>').replace('artcheck_1119.html', 'artcheck_1215.html')
assert 'artcheck_1215.html' in s and 'sanninbanashi' in s and '12/15 の記事3本' in s
exec(compile(s, 'mk', 'exec'))
