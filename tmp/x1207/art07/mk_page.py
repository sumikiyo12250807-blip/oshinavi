# -*- coding: utf-8 -*-
# 12/7 記事3本の確認ページ（本文＋出典URL）→ artcheck_1207.html（x1206/art06/mk_page.py の形）
import io
A = 'C:/Users/user/oshinavi/tmp/x1207/art07/'
s = io.open('C:/Users/user/oshinavi/tmp/x1119/art19/mk_page.py', encoding='utf-8').read()
s = s.replace("A = 'C:/Users/user/oshinavi/tmp/x1119/art19/'", "A = '%s'" % A)
s = s.replace("ARTS = [('daibakushow', 'DAIBAKUSHOW 2026'), ('asagaya', '阿佐ヶ谷姉妹 ミーツ オーケストラ'), ('plastictree', 'Plastic Tree 年末公演')]",
              "ARTS = [('funaki', '舟木一夫コンサート（長野 R9年 4/9・12/11 一般発売）'), ('nakagawa', '中川晃教コンサート at 紀尾井ホール（R9年 2/21・12/11 一般発売）'), ('achaco', 'Achaco！！ ちょんまげラーメン・EXIT・ダイタク（ルミネtheよしもと R9年 2/14・12/10 一般発売）')]")
a = s.index('NOTES = ['); b = s.index(']\n', a) + 2
NOTES = io.open(A + 'notes.txt', encoding='utf-8').read().strip().splitlines() if __import__('os').path.exists(A + 'notes.txt') else []
s = s[:a] + 'NOTES = %r\n' % NOTES + s[b:]
s = s.replace('<h1>11/19 の記事3本（11/21・11/22 発売の組）</h1>', '<h1>12/7 の記事3本（12/10・12/11 発売の組）</h1>').replace('artcheck_1119.html', 'artcheck_1207.html')
assert 'artcheck_1207.html' in s and 'funaki' in s and '12/7 の記事3本' in s
exec(compile(s, 'mk', 'exec'))
