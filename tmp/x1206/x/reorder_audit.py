# -*- coding: utf-8 -*-
# 総ざらいを先に回すための組み直し（ぴあは同時に1本だけのまま）
#  ① audit_1207.py＝待つ相手を noon06b.done → heal_pm06 の「おわり」に替え、終わったら audit_1207.done を置く
#  ② noon06b.py＝最初に audit_1207.done を待つ（最長40分・総ざらいが止まっても見直しは進む）
import io
R = 'C:/Users/user/oshinavi/tmp/x1206/'
a = io.open(R + 'x/audit_1207.py', encoding='utf-8').read()
old = "while not os.path.exists('tmp/x1206/noon06b.done'):\n    time.sleep(30)\nprint(time.strftime('%H:%M:%S'), 'noon06b 終わった → 総ざらい開始', flush=True)"
new = ("def _heal_done():\n    try:\n        return 'おわり' in io.open('tmp/x1206/heal_pm06.txt', encoding='utf-8').read()\n    except Exception:\n        return False\n"
       "while not _heal_done():\n    time.sleep(30)\nprint(time.strftime('%H:%M:%S'), 'heal_pm06 終わった → 総ざらい開始（noon06b は総ざらいのあと）', flush=True)\n"
       "import atexit\natexit.register(lambda: io.open('tmp/x1206/x/audit_1207.done', 'w', encoding='utf-8').write(time.strftime('%H:%M:%S')))")
assert old in a
a = a.replace(old, new)
io.open(R + 'x/audit_1207.py', 'w', encoding='utf-8').write(a)
n = io.open(R + 'noon06b.py', encoding='utf-8').read()
if 'audit_1207.done' not in n:
    lines = n.split('\n')
    i = max(k for k, l in enumerate(lines[:40]) if l.startswith('import') or l.startswith('from'))
    lines.insert(i + 1, "import os as _o, time as _t\n_t0 = _t.time()\nwhile not _o.path.exists('C:/Users/user/oshinavi/tmp/x1206/x/audit_1207.done') and _t.time() - _t0 < 2400:\n    _t.sleep(20)   # 12/6夕 X の総ざらいを先に（ぴあを同時に引かない）")
    io.open(R + 'noon06b.py', 'w', encoding='utf-8').write('\n'.join(lines))
print('ok')
