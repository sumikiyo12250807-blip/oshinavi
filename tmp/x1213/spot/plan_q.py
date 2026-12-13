# -*- coding: utf-8 -*-
import io
p = 'C:/Users/user/oshinavi/plan.md'
s = io.open(p, encoding='utf-8', newline='').read()
k = '  - ❓🌙 夜に聞く（お疲れ様で）：47982／65972 岡本知高を1枚にしてよいか・64307 isle bebe のジャンル'
assert s.count(k) == 1
s = s.replace(k, k.replace('64307 isle bebe のジャンル', '64307 isle bebe のジャンル・31897 海宝直人の大阪（梅田ドラマシティ）の e+ 3枠は e+ のページがなくなり e+ の検索にも出ない（ぴあの一般は残る）＝外してよいか・12/17 まとめの字幕のカミサマパレード 61672 が3行（22:00・22:15・22:30・県が空）＝1行にするか'), 1)
io.open(p, 'w', encoding='utf-8', newline='').write(s)
print('ok')
