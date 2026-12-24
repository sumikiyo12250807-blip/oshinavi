# -*- coding: utf-8 -*-
# 12/24 FC の係が取ってきたページの写し（fc_*.txt・fc_*.txt.html）を art24 の中だけ消す（fc.md と fc_brief.md は残す）
import glob, os
D = 'C:/Users/user/oshinavi/tmp/x1224/art24/'
n = 0
for p in glob.glob(D + 'fc_*'):
    b = os.path.basename(p)
    if b in ('fc.md', 'fc_brief.md'):
        continue
    if b.endswith('.txt') or b.endswith('.html'):
        os.remove(p); n += 1
print('消した', n, '残り', sorted(os.path.basename(p) for p in glob.glob(D + 'fc_*')))
