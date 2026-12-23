# -*- coding: utf-8 -*-
# 12/23 記事3本の確認ページ（本文＋出典URL）→ artcheck_1223.html（x1222/art22/mk_page.py の形）
import io
A = 'C:/Users/user/oshinavi/tmp/x1223/art23/'
s = io.open('C:/Users/user/oshinavi/tmp/x1119/art19/mk_page.py', encoding='utf-8').read()
s = s.replace("A = 'C:/Users/user/oshinavi/tmp/x1119/art19/'", "A = '%s'" % A)
s = s.replace("ARTS = [('daibakushow', 'DAIBAKUSHOW 2026'), ('asagaya', '阿佐ヶ谷姉妹 ミーツ オーケストラ'), ('plastictree', 'Plastic Tree 年末公演')]",
              "ARTS = [('fukuyamaaoi', '福山蒼井トークショー2027春（12/28 一般発売）'), ('kanpei', '寛平GM 新喜劇出前ツアー2026 神奈川・岩手（12/26 一般発売）'), ('doublehigashi', 'ダブルヒガシのダイエットシアターAGAIN（12/26 一般発売）')]")
a = s.index('NOTES = ['); b = s.index(']\n', a) + 2
NOTES = io.open(A + 'notes.txt', encoding='utf-8').read().strip().splitlines()
s = s[:a] + 'NOTES = %r\n' % NOTES + s[b:]
s = s.replace('<h1>11/19 の記事3本（11/21・11/22 発売の組）</h1>', '<h1>12/23 の記事3本（12/26・12/28 発売の組）</h1>').replace('artcheck_1119.html', 'artcheck_1223.html')
assert 'artcheck_1223.html' in s and "'kanpei'" in s and '12/23 の記事3本' in s
exec(compile(s, 'mk', 'exec'))
