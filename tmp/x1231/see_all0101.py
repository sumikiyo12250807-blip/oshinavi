# -*- coding: utf-8 -*-
# 4f02ebfcc47e（tickebo の commit）に混ざった「ぴあ全体の締切」の直しを1枚ずつ見る（書かない）
import subprocess, sys
sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
g = lambda r: {e['id']: e for e in C.load(subprocess.run(['git', 'show', r + ':index.html'], capture_output=True).stdout.decode('utf-8'))}
A, B = g('80278634f3d5'), g('4f02ebfcc47e')
print('カード', len(A), '→', len(B), '消えた', sorted(set(A) - set(B)), '増えた', sorted(set(B) - set(A)))
for i in sorted(B):
    a, b = A.get(i), B[i]
    if a == b: continue
    print('\nid', i, b.get('name', '')[:50], b.get('date'))
    if a is None:
        for t in b['tickets']: print('   新', t)
        continue
    for k in sorted(set(a) | set(b)):
        if k != 'tickets' and a.get(k) != b.get(k): print('   欄', k, a.get(k), '→', b.get(k))
    for t in a['tickets']:
        if t not in b['tickets']: print('   −', t)
    for t in b['tickets']:
        if t not in a['tickets']: print('   ＋', t)
