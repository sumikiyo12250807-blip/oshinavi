# -*- coding: utf-8 -*-
import io
p = 'C:/Users/user/oshinavi/tmp/x1225/art25/artcheck_1225.html'
s = io.open(p, encoding='utf-8').read()
if not s.startswith('<!DOCTYPE'):
    i = s.index('</title>') + 8; j = s.index('</style>') + 8
    s = ('<!DOCTYPE html>\n<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n' + s[:i]
         + '\n<meta name="claude:search" content="OSHINAVI の読み物記事3本（麻倉もも・ドンデコルテ・四月は君の嘘コンサート）を公開の前に読んで確かめるページ。本文と、どの文をどのURLで確かめたかの出典が並ぶ。">'
         + s[i:j] + '\n</head><body>' + s[j:] + '\n</body></html>')
    io.open(p, 'w', encoding='utf-8').write(s)
print(s[:200])
