# -*- coding: utf-8 -*-
# 12/27 の確認ページの道具を 12/26 から写す＋plan.md に登録の抜け2件を残す
import io
R = 'C:/Users/user/oshinavi/'
s = io.open(R + 'tmp/x1226/art26/mk_page.py', encoding='utf-8').read()
s = s.replace('x1226/art26', 'x1227/art27').replace('x1225/art25', 'x1226/art26').replace('artcheck_1226', 'artcheck_1227').replace('artcheck_1225', 'artcheck_1226')
s = s.replace('12/26 記事3本', '12/27 記事3本').replace('12/26 の記事3本', '12/27 の記事3本').replace('12月26日', '12月27日')
a = s.index('A = ['); b = s.index('\n', a)
s = s[:a] + "A = [('ikue50', '榊原郁恵 芸能生活50周年記念公演（大阪 1/7 発売）'), ('kobayashiakira', '小林旭 芸能生活70周年記念コンサート（1/8 発売）'), ('nishiyama', '西山宏太朗 おむすびツアー（大阪 抽選3次 1/9 から）')]" + s[b:]
s = s.replace('東京女子プロレス・あやめ十八番・FEST VAINQUEUR', '榊原郁恵・小林旭・西山宏太朗')
assert 'VAINQUEUR' not in s and 'x1226/art26/artcheck_1226.html' in s and "D = 'C:/Users/user/oshinavi/tmp/x1227/art27/'" in s and 'x1225' not in s
io.open(R + 'tmp/x1227/art27/mk_page.py', 'w', encoding='utf-8').write(s)

p = R + 'plan.md'
t = io.open(p, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in t else '\n'
key = '書き手の係が動作中・もう一度出さない'
assert t.count(key) == 1, t.count(key)
t = t.replace(key, '本文3本できた・独立の確かめの係が動作中・もう一度出さない')
i = t.index('独立の確かめの係が動作中'); j = t.index(nl, i)
add = ('- 🔧 12/27 記事の下調べで見つけた登録の直し2件（確かめの係の返事 fc.md を見てから・ぴあは振り分けのあとに読む）＝'
       '①52920 榊原郁恵 大阪：ぴあの抽選の先行（〜R9年 1/4 11:00 と書き手の係の報告）が登録にない '
       '②51208 西山宏太朗：公式の新しい名前「西山宏太朗 ワンマンライブ おむすびツアー」')
t = t[:j] + nl + add + t[j:]
io.open(p, 'w', encoding='utf-8', newline='').write(t)
print('ok')
