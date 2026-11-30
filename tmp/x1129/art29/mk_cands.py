# -*- coding: utf-8 -*-
# x1128/art28/cands.py を 11/29 用に写す（11/30〜12/3 に発売が始まる・最後の締切 12/17 以降・置き場所 x1129/art29）
import io
s = io.open('C:/Users/user/oshinavi/tmp/x1128/art28/cands.py', encoding='utf-8').read()
for a, b in (("'2026-11-29' <= (t.get('startDate') or '') <= '2026-12-02'", "'2026-11-30' <= (t.get('startDate') or '') <= '2026-12-03'"),
             ("if last < '2026-12-16':", "if last < '2026-12-17':"),
             ("tmp/x1128/art28/cands.txt", "tmp/x1129/art29/cands.txt"),
             ("# 11/28 記事の候補：11/29〜12/2", "# 11/29 記事の候補：11/30〜12/3")):
    assert a in s, a
    s = s.replace(a, b)
io.open('C:/Users/user/oshinavi/tmp/x1129/art29/cands.py', 'w', encoding='utf-8').write(s)
print('ok')
