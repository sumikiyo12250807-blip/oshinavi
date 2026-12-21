# -*- coding: utf-8 -*-
# 夜通しの道具の commit 文の末尾を今のセッションに直す（鎖はまだ 0:30 待ち＝これから読まれる）
import io
D = 'C:/Users/user/oshinavi/tmp/x1221/'
OLD = 'session_01FQDm48KJEd5Ez9uEb73YBD'
NEW = 'session_01FQDm48iBQVMjMGHZ7aWJj4'
for f in ('night_1221.py', 'night_more21.py', 'night_extra21.py', 'night_collect21.py', 'night_onsale21.py',
          'overnight_1221.py', 'ov_night21.py', 'night_fany21.py', 'pref21n.py', 'corich21.py'):
    p = D + f
    s = io.open(p, encoding='utf-8', newline='').read()
    n = s.count(OLD)
    if n:
        io.open(p, 'w', encoding='utf-8', newline='').write(s.replace(OLD, NEW))
    print(f, n)
