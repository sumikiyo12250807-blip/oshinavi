# -*- coding: utf-8 -*-
# 12/13 記事3本の確認ページ（本文＋出典URL）→ artcheck_1213.html（x1212/art12/mk_page.py の形）
import io
A = 'C:/Users/user/oshinavi/tmp/x1213/art13/'
s = io.open('C:/Users/user/oshinavi/tmp/x1119/art19/mk_page.py', encoding='utf-8').read()
s = s.replace("A = 'C:/Users/user/oshinavi/tmp/x1119/art19/'", "A = '%s'" % A)
s = s.replace("ARTS = [('daibakushow', 'DAIBAKUSHOW 2026'), ('asagaya', '阿佐ヶ谷姉妹 ミーツ オーケストラ'), ('plastictree', 'Plastic Tree 年末公演')]",
              "ARTS = [('lastdance', '朗読劇「ラストダンスは私に」～岩谷時子物語～（R9年 1/27〜1/31・12/16 先着先行）'), ('giselle', '東京バレエ団「ジゼル」全2幕 川口（R9年 5/1〜5/5・12/17 一般発売）'), ('senju', '千住真理子 ヴァイオリン・リサイタル みなとみらい（R9年 5/20・12/17 一般発売）')]")
a = s.index('NOTES = ['); b = s.index(']\n', a) + 2
NOTES = io.open(A + 'notes.txt', encoding='utf-8').read().strip().splitlines()
s = s[:a] + 'NOTES = %r\n' % NOTES + s[b:]
s = s.replace('<h1>11/19 の記事3本（11/21・11/22 発売の組）</h1>', '<h1>12/13 の記事3本（12/16・12/17 発売の組）</h1>').replace('artcheck_1119.html', 'artcheck_1213.html')
assert 'artcheck_1213.html' in s and 'lastdance' in s and '12/13 の記事3本' in s
exec(compile(s, 'mk', 'exec'))
