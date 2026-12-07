# -*- coding: utf-8 -*-
# 「ここからが日時の話。」のようなつなぎの行が1本に4回出てくる＝日時・料金・チケットへのつなぎだけ外す（中身の段の入口は残す）
import io, re
D = 'C:/Users/user/oshinavi/tmp/x1207/art07/'
DROP = re.compile(r'^ここからが(日時と料金|日時|チケット)の話。$')
for s in ('funaki', 'nakagawa', 'achaco'):
    L = io.open(D + s + '.md', encoding='utf-8').read().split('\n')
    n = [x for x in L if not DROP.match(x)]
    io.open(D + s + '.md', 'w', encoding='utf-8', newline='\n').write('\n'.join(n))
    print(s, '外した', len(L) - len(n), '残りの「ここからが」', sum(1 for x in n if x.startswith('ここからが')))
