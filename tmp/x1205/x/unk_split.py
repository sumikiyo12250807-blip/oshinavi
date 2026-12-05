# -*- coding: utf-8 -*-
# 調べていない名前を「お笑い以外の行」と「お笑い」に分ける（素材のジャンルで）→ names_pri.txt / names_rest.txt ＋ fol_brief の行数を合わせる
import io, json, re
D = 'C:/Users/user/oshinavi/tmp/x1205/x/'
names = [l for l in io.open(D + 'names_1206.txt', encoding='utf-8').read().splitlines() if l.strip()]
pk = json.load(io.open(D + 'pick_1206.json', encoding='utf-8'))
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
b = io.open(D + 'fol_brief.md', encoding='utf-8').read()
b = re.sub(r'names_pri\.txt（\d+行', 'names_pri.txt（%d行' % len(pri), b)
b = re.sub(r'names_rest\.txt（\d+行', 'names_rest.txt（%d行' % len(rest), b)
b = b.replace('17:15 になったら', '17:20 になったら')
io.open(D + 'fol_brief.md', 'w', encoding='utf-8').write(b)
io.open(D + 'unk_split.txt', 'w', encoding='utf-8').write('%d %d %d\n' % (len(pri), len(rest), len(g)))
print(len(pri), len(rest), len(g))
