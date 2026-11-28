# -*- coding: utf-8 -*-
# x1127/art27/cands.py を 11/28 用に写す（11/29〜12/2 に発売が始まる・最後の締切 12/16 以降・置き場所 x1128/art28）
import io, re
s = io.open('C:/Users/user/oshinavi/tmp/x1127/art27/cands.py', encoding='utf-8').read()
for a, b in (("'2026-11-28' <= (t.get('startDate') or '') <= '2026-12-01'", "'2026-11-29' <= (t.get('startDate') or '') <= '2026-12-02'"),
             ("if last < '2026-12-15':", "if last < '2026-12-16':"),
             ("tmp/x1127/art27/cands.txt", "tmp/x1128/art28/cands.txt"),
             ("# 11/27 記事の候補：11/28〜12/1", "# 11/28 記事の候補：11/29〜12/2")):
    assert a in s, a
    s = s.replace(a, b)
io.open('C:/Users/user/oshinavi/tmp/x1128/art28/cands.py', 'w', encoding='utf-8').write(s)
print('ok')
