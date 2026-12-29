# -*- coding: utf-8 -*-
# 12/29 確認ページ（mk_page.py）を 12/28 から写す（本文・sources.md・notes.txt がそろってから mk_page.py を回す）
import io
R = 'C:/Users/user/oshinavi/tmp/'; O, D = R + 'x1228/art28/', R + 'x1229/art29/'
p = io.open(O + 'mk_page.py', encoding='utf-8').read()
i = p.index('A = ['); j = p.index('\n', i)
p = p[:i] + "A = [('flowercompanyz', 'フラワーカンパニーズ（一般 1/9）'), ('lisani2027', 'LISANI!TOKYO 2027（1/8）'), ('arimura', '有村竜太朗（一般 1/10）')]" + p[j:]
p = p.replace("tmp/x1227/art27/artcheck_1227.html", "tmp/x1228/art28/artcheck_1228.html").replace("D = 'C:/Users/user/oshinavi/tmp/x1228/art28/'", "D = 'C:/Users/user/oshinavi/tmp/x1229/art29/'").replace("D + 'artcheck_1228.html'", "D + 'artcheck_1229.html'")
p = p.replace('12月28日', '12月29日').replace('12/28 の記事3本', '12/29 の記事3本').replace('12/28 記事3本', '12/29 記事3本').replace('宝塚歌劇 宙組・ハンバート ハンバート・M-1グランプリ2026 スペシャルツアー', 'フラワーカンパニーズ・LISANI!TOKYO 2027・有村竜太朗')
assert '宝塚' not in p and '12/28 ' not in p and "D + 'artcheck_1229.html'" in p and 'tmp/x1229/art29/' in p
compile(p, 'mk_page', 'exec'); io.open(D + 'mk_page.py', 'w', encoding='utf-8').write(p); print('ok')
