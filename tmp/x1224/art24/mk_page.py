# -*- coding: utf-8 -*-
# 12/24 記事3本の確認ページ（本文＋出典URL）→ artcheck_1224.html（x1223/art23/mk_page.py の形）
import io
A = 'C:/Users/user/oshinavi/tmp/x1224/art24/'
s = io.open('C:/Users/user/oshinavi/tmp/x1119/art19/mk_page.py', encoding='utf-8').read()
s = s.replace("A = 'C:/Users/user/oshinavi/tmp/x1119/art19/'", "A = '%s'" % A)
s = s.replace("ARTS = [('daibakushow', 'DAIBAKUSHOW 2026'), ('asagaya', '阿佐ヶ谷姉妹 ミーツ オーケストラ'), ('plastictree', 'Plastic Tree 年末公演')]",
              "ARTS = [('asaikenichi', '浅井健一 SEA SIDE DUCK 大阪・長崎（12/25 先着一般発売）'), ('tenshin', '天津ロード〜ちょうど6年前に〜（12/27 一般発売）'), ('kinzokubat', '金属バットの声流電刹ライブ2027（12/29 一般発売）')]")
a = s.index('NOTES = ['); b = s.index(']\n', a) + 2
NOTES = io.open(A + 'notes.txt', encoding='utf-8').read().strip().splitlines()
s = s[:a] + 'NOTES = %r\n' % NOTES + s[b:]
s = s.replace('<h1>11/19 の記事3本（11/21・11/22 発売の組）</h1>', '<h1>12/24 の記事3本（12/25・12/27・12/29 発売の組）</h1>').replace('artcheck_1119.html', 'artcheck_1224.html')
assert 'artcheck_1224.html' in s and "'tenshin'" in s and '12/24 の記事3本' in s
exec(compile(s, 'mk', 'exec'))
