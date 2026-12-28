# -*- coding: utf-8 -*-
# 12/28 記事3本の確認ページ＝12/25 の見た目を写す。notes.txt（1行1つ）が「見てほしいところ」
import html, io, re
D = 'C:/Users/user/oshinavi/tmp/x1228/art28/'
o = io.open('C:/Users/user/oshinavi/tmp/x1227/art27/artcheck_1227.html', encoding='utf-8').read()
css = re.search(r'<style>.*?</style>', o, re.S).group(0)
A = [('londonway', '宝塚歌劇 宙組『The London Way』（東京の先行 1/6・兵庫の一般 1/9）'), ('humbert', 'ハンバート ハンバート TOUR 2027「今日も快晴」（北海道の先行 1/5）'), ('m1tour', 'M-1グランプリ2026 スペシャルツアー（一般 1/9 10:00）')]
rd = lambda f: io.open(D + f, encoding='utf-8').read().strip()
e = lambda t: html.escape(t, quote=False)
notes = ''.join('<li>%s</li>' % e(l) for l in rd('notes.txt').splitlines() if l.strip())
nav = ''.join('<a href="#%s">%s</a>' % (k, e(t)) for k, t in A)
arts = ''.join('<article id="%s"><h2>%s</h2><div class="meta">%d字</div><div class="txt">%s</div></article>\n' % (k, e(t), len(rd(k + '.md').replace('\n', '')), e(rd(k + '.md'))) for k, t in A)
src = re.sub(r'(https?://[^\s<]+)', r'<a href="\1">\1</a>', e(rd('sources.md')))
s = ('<!DOCTYPE html>\n<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n<title>12月28日の記事3本 確認用</title>\n'
     '<meta name="claude:search" content="OSHINAVI の読み物記事3本（宝塚歌劇 宙組・ハンバート ハンバート・M-1グランプリ2026 スペシャルツアー）を公開の前に読んで確かめるページ。本文と、どの文をどのURLで確かめたかの出典が並ぶ。">\n'
     '<meta name="claude:viewport-fit-sides" content="cover">\n' + css + '\n</head><body>\n<div class="wrap">\n<h1>12/28 の記事3本</h1>\n<div class="note"><b>見てほしいところ</b><ul>' + notes + '</ul></div>\n<nav>' + nav
     + '<a href="#src">出典URL</a></nav>\n' + arts + '<article id="src"><h2>出典URL</h2><div class="src">' + src + '</div></article>\n</div>\n</body></html>')
io.open(D + 'artcheck_1228.html', 'w', encoding='utf-8').write(s)
print('ok', len(s))
