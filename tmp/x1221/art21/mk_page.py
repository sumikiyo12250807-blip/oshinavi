# -*- coding: utf-8 -*-
# 12/21 記事3本の確認ページ（本文＋出典URL）→ artcheck_1221.html（x1219/art19/mk_page.py の形）
import io
A = 'C:/Users/user/oshinavi/tmp/x1221/art21/'
s = io.open('C:/Users/user/oshinavi/tmp/x1119/art19/mk_page.py', encoding='utf-8').read()
s = s.replace("A = 'C:/Users/user/oshinavi/tmp/x1119/art19/'", "A = '%s'" % A)
s = s.replace("ARTS = [('daibakushow', 'DAIBAKUSHOW 2026'), ('asagaya', '阿佐ヶ谷姉妹 ミーツ オーケストラ'), ('plastictree', 'Plastic Tree 年末公演')]",
              "ARTS = [('julie', '沢田研二 LIVE 2027『NoWarの祈り』（12/25 一般発売）'), ('godiego', 'ゴダイゴ LINE CUBE SHIBUYA（12/25 先行）'), ('lynch', 'lynch. ZEPP TOUR’27（12/26 一般発売）')]")
a = s.index('NOTES = ['); b = s.index(']\n', a) + 2
NOTES = io.open(A + 'notes.txt', encoding='utf-8').read().strip().splitlines()
s = s[:a] + 'NOTES = %r\n' % NOTES + s[b:]
s = s.replace('<h1>11/19 の記事3本（11/21・11/22 発売の組）</h1>', '<h1>12/21 の記事3本（12/25・12/26 発売の組）</h1>').replace('artcheck_1119.html', 'artcheck_1221.html')
assert 'artcheck_1221.html' in s and "'julie'" in s and '12/21 の記事3本' in s
exec(compile(s, 'mk', 'exec'))
