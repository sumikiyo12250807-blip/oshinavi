# -*- coding: utf-8 -*-
# 朝の便を始める前の支度：① apply26 から済んだ削除の段を外す ② night25_pia（夜通しの最後・ぴあ）は朝の振り分けが終わるまで待つ（最大5時間）
import io, os
os.chdir('C:/Users/user/oshinavi')
p = 'tmp/x1226/apply26.py'; s = io.open(p, encoding='utf-8', newline='').read()
a = "for f in ('del_run.py', 'heal_apply26.py'):"; assert s.count(a) == 1
s = s.replace(a, "for f in ('heal_apply26.py',):   # del_run は 05:31 に済み"); compile(s, p, 'exec')
io.open(p, 'w', encoding='utf-8', newline='').write(s)
p = 'tmp/x1225/night25_pia.py'; s = io.open(p, encoding='utf-8', newline='').read()
assert 'after_push26.done' not in s
nl = '\r\n' if '\r\n' in s else '\n'
a = [x for x in s.split(nl) if x.startswith("L = io.open(D + 'night25_pia.txt'")]; assert len(a) == 1
b = ["# 🆕12/26 朝の便（morning_go26＝ぴあのヒールと振り分けの照合）と同時にぴあを読まない＝終わるまで待つ（最大5時間）",
     "import os as _o, time as _t", "_t0 = _t.time()",
     "while _o.path.exists('C:/Users/user/oshinavi/tmp/x1226/morning_go26.started') and not _o.path.exists('C:/Users/user/oshinavi/tmp/x1226/after_push26.done') and _t.time() - _t0 < 18000:",
     "    _t.sleep(30)"]
s = s.replace(a[0], nl.join(b + [a[0]])); compile(s, p, 'exec')
io.open(p, 'w', encoding='utf-8', newline='').write(s)
io.open('tmp/x1226/morning_go26.started', 'w').write('1')
print('ok')
