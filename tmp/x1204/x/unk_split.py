# -*- coding: utf-8 -*-
# 調べていない名前を「お笑い以外の行」と「お笑い」に分ける（素材のジャンルで）→ names_pri.txt / names_rest.txt
import io, json, re
D = 'C:/Users/user/oshinavi/tmp/x1204/x/'
names = io.open(D + 'names_1205.txt', encoding='utf-8').read().splitlines()
pk = json.load(io.open(D + 'pick_1205.json', encoding='utf-8'))
g = {}
def walk(o):
    if isinstance(o, dict):
        a = o.get('artist') or o.get('name')
        if a and o.get('genre'):
            g.setdefault(a, set()).update(o['genre'] if isinstance(o['genre'], list) else [o['genre']])
        for v in o.values():
            walk(v)
    elif isinstance(o, list):
        for v in o:
            walk(v)
walk(pk)
pri, rest = [], []
for n in names:
    gs = g.get(n, set())
    (rest if gs and gs <= {'owarai'} else pri).append(n)
io.open(D + 'names_pri.txt', 'w', encoding='utf-8').write('\n'.join(pri) + '\n')
io.open(D + 'names_rest.txt', 'w', encoding='utf-8').write('\n'.join(rest) + '\n')
print(len(pri), len(rest), len(g))
