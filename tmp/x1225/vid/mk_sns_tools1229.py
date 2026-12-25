# -*- coding: utf-8 -*-
# 12/29 のコピーのページ・公開用・インスタ用の道具を 12/28 から写す
import io, os
S, T = 'C:/Users/user/oshinavi/tmp/x1223/vid/', 'C:/Users/user/oshinavi/tmp/x1225/vid/'
io.open(T + 'sns_note1229.txt', 'w', encoding='utf-8').write(
    '動画は2本ともすちこの OK 済み（12/25）。名前と時刻は、動画に流れる発売の一覧だけから。動画と表紙は Downloads の oshinavi_1229_…。')
for f in ('sns_page', 'pub_sns', 'insta'):
    t = io.open(S + f + '1228.py', encoding='utf-8').read()
    t = t.replace("'12/27' not in s", "'12/@@' not in s").replace('x1223', 'x1225').replace('1228', '1229').replace('12/28', '12/29').replace('12月28日', '12月29日').replace('12/@@', '12/28')
    if f == 'insta':
        assert ', 37):' in t
        t = t.replace(', 37):', ', 39):').replace('37・38', '39・40')
    compile(t, f, 'exec')
    io.open(T + f + '1229.py', 'w', encoding='utf-8').write(t)
print('ok')
