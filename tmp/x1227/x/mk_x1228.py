# -*- coding: utf-8 -*-
# 12/27 発売の X 準備の道具を 12/28 発売用に写す（日付は大きい方から1日ずらす・置き場 x1226→x1227）→ 下ごしらえを回す
import io, subprocess, sys
S = 'C:/Users/user/oshinavi/tmp/x1226/x/'
D = 'C:/Users/user/oshinavi/tmp/x1227/x/'
def shift(s):
    s = s.replace('x1226', '@@DIR@@')
    s = s.replace('2026-12-29', '2026-12-30').replace('2026-12-28', '2026-12-29').replace('2026-12-27', '2026-12-28')
    s = s.replace('12/29', '12/30').replace('12/28', '12/29').replace('12/27(日)', '12/28(月)')
    s = s.replace('1227', '1228')
    return s.replace('@@DIR@@', 'x1227')
for a, b in (('pick.py', 'pick.py'), ('material_1227.py', 'material_1228.py'), ('count_rest.py', 'count_rest.py'),
             ('rank_1227.py', 'rank_1228.py'), ('run_prep.py', 'run_prep.py'), ('audit_1227.py', 'audit_1228.py')):
    s = shift(io.open(S + a, encoding='utf-8').read())
    assert 'x1226' not in s and '2026-12-27' not in s and '1227' not in s.replace('x1227', ''), a
    compile(s, b, 'exec')
    io.open(D + b, 'w', encoding='utf-8').write(s)
    print(b, [l.strip() for l in s.splitlines() if '12/' in l or '2026-12' in l][:6])
r = subprocess.run([sys.executable, '-X', 'utf8', D + 'run_prep.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
print(r.returncode, r.stdout, r.stderr[-1500:])
print(io.open(D + 'prep.txt', encoding='utf-8').read())
