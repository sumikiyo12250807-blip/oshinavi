# -*- coding: utf-8 -*-
# 12/8 夜中 HEAD比べ 950件の中身＝消えた枠の飛び先の売り場ごとに数える（vendor_sweep の heal か、それ以外か）
import io, os, re, subprocess, sys
from collections import Counter
os.chdir('C:/Users/user/oshinavi')
r = subprocess.run([sys.executable, 'tmp/heal_head_compare_1805.py'], capture_output=True, text=True, encoding='utf-8', errors='replace',
                   env=dict(os.environ, PYTHONIOENCODING='utf-8'))
t = r.stdout
io.open('tmp/x1207/cmp950_raw.txt', 'w', encoding='utf-8').write(t)
c = Counter()
for u in re.findall(r'https?://([^/\s]+)', t):
    c[u] += 1
lines = t.splitlines()
io.open('tmp/x1207/cmp950.txt', 'w', encoding='utf-8').write('行 %d\n%s\n\n先頭80行\n%s\n' % (len(lines), '\n'.join('%s %d' % kv for kv in c.most_common(30)), '\n'.join(lines[:80])))
print(len(lines))
