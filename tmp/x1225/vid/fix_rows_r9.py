# -*- coding: utf-8 -*-
# 行の道具：「（R9年 2/6 14:30公演）」の R9年 を県と読んでいた → 県の名前の時だけ使い、ちがえばカードの県（なければ空）
import io
for p in ('tmp/x1223/vid/rows1228.py', 'tmp/x1225/vid/rows1229.py'):
    p = 'C:/Users/user/oshinavi/' + p
    s = io.open(p, encoding='utf-8', newline='').read()
    a = "    p = ms[-1] if ms else (e.get('prefecture') or '')"
    assert s.count(a) == 1, p
    s = s.replace(a, "    ms = [x for x in ms if not re.match(r'R?\\d', x)]                 # 12/25 「R9年」は県ではない\n    p = ms[-1] if ms else (e.get('prefecture') or '')".replace('\n', '\r\n' if '\r\n' in s else '\n'))
    io.open(p, 'w', encoding='utf-8', newline='').write(s)
    print('ok', p)
