# -*- coding: utf-8 -*-
# 12/2 記事3本の道具を 12/1（tmp/x1201/art01）から写す：候補＝12/3〜12/6 に発売が始まる枠・最後の締切 12/20 以降
import io
S = 'C:/Users/user/oshinavi/tmp/x1201/art01/'
D = 'C:/Users/user/oshinavi/tmp/x1202/art02/'
s = io.open(S + 'cands.py', encoding='utf-8').read()
for a, b in [("# 12/1 記事の候補：12/2〜12/5", "# 12/2 記事の候補：12/3〜12/6"), ("'2026-12-02' <= (t.get('startDate') or '') <= '2026-12-05'", "'2026-12-03' <= (t.get('startDate') or '') <= '2026-12-06'"),
             ("if last < '2026-12-19':", "if last < '2026-12-20':"), ("tmp/x1201/art01/cands.txt", "tmp/x1202/art02/cands.txt")]:
    assert s.count(a) == 1, a
    s = s.replace(a, b)
io.open(D + 'cands.py', 'w', encoding='utf-8').write(s)
d = io.open(S + 'dump.py', encoding='utf-8').read()
io.open(D + 'dump_tmpl.py', 'w', encoding='utf-8').write(d)
print('ok')
