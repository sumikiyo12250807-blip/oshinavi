# -*- coding: utf-8 -*-
# 12/4 記事の候補出し＝12/3 の cands.py を写す（発売 12/5〜12/8・締切 12/22 以降・昨日の3組も外す）
import io
R = 'C:/Users/user/oshinavi/tmp/'
s = io.open(R + 'x1203/art03/cands.py', encoding='utf-8').read()
s = s.replace("'2026-12-04' <= (t.get('startDate') or '') <= '2026-12-07'", "'2026-12-05' <= (t.get('startDate') or '') <= '2026-12-08'")
s = s.replace("last < '2026-12-21'", "last < '2026-12-22'")
s = s.replace("'山里亮太']", "'山里亮太', 'しずる', '木村家', '鳥羽一郎', 'ソッリマ']")
s = s.replace('x1203/art03/cands.txt', 'x1204/art04/cands.txt').replace('12/3 記事の候補', '12/4 記事の候補')
assert "2026-12-05" in s and 'ソッリマ' in s and 'x1204/art04' in s
io.open(R + 'x1204/art04/cands.py', 'w', encoding='utf-8').write(s)
print('ok')
