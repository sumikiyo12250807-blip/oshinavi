# -*- coding: utf-8 -*-
# 記録の中の github の持ち主の名前を *** に伏せる（名前そのものはここに書かない）
import io, re, sys
for p in sys.argv[1:]:
    s = io.open(p, encoding='utf-8').read()
    n = re.sub(r'github\.com/[^/\s]+/', 'github.com/***/', s)
    if n != s:
        io.open(p, 'w', encoding='utf-8').write(n)
        print('masked', p)
