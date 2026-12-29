# -*- coding: utf-8 -*-
"""朝の数え直し（読むだけ）：カードの数・新着の数を、夜の始まりと今で比べる"""
import sys, subprocess, re, collections
sys.path.insert(0, 'tools')
import compact_events as C

def load(rev=None):
    if rev:
        b = subprocess.run(['git', 'show', rev + ':index.html'], capture_output=True).stdout
    else:
        b = open('index.html', 'rb').read()
    t = b.decode('utf-8')
    a, z, E = C.locate(t)
    return t, E

def isnew(e):
    g = e.get('genre')
    g = g if isinstance(g, list) else [g]
    return 'new' in g or bool(e.get('new'))

t, E = load()
t0, E0 = load('13b547d4cd47')
i0 = {e['id'] for e in E0}
i1 = {e['id'] for e in E}
print('いま カード', len(E), '新着', sum(map(isnew, E)))
print('夜の始まり カード', len(E0), '新着', sum(map(isnew, E0)))
add = [e for e in E if e['id'] not in i0]
print('増えた', len(add), '消えた', sorted(i0 - i1))
def vend(e):
    s = str(e)
    for k, n in (('t.pia', 'ぴあ'), ('w.pia', 'ぴあ'), ('tiget', 'TIGET'), ('ticketpay', 'チケットペイ'), ('rakuten', '楽天'), ('bleague', 'Bリーグ'), ('corich', 'CoRich'), ('fany', 'FANY'), ('eplus', 'e+')):
        if k in s.lower():
            return n
    return 'ほか'
print(collections.Counter(map(vend, add)))
print(collections.Counter(str(e.get('genre')) for e in E if isnew(e)).most_common(5))
m = re.search(r'NEW_ORDER\s*=\s*\[(.*?)\]', t, re.S)
print('NEW_ORDER', len(re.findall(r'\d+', m.group(1))) if m else None)
