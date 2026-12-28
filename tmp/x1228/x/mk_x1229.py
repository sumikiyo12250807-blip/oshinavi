# -*- coding: utf-8 -*-
# 12/28 発売の X 準備の道具を 12/29 発売用に写す（日付は大きい方から1日ずらす・置き場 x1227→x1228）→ 下ごしらえを回す
import io, os, subprocess, sys
S = 'C:/Users/user/oshinavi/tmp/x1227/x/'
D = 'C:/Users/user/oshinavi/tmp/x1228/x/'
os.makedirs(D + 'post', exist_ok=True)
def shift(s):
    s = s.replace('x1227', '@@DIR@@')
    s = s.replace('2026-12-30', '2026-12-31').replace('2026-12-29', '2026-12-30').replace('2026-12-28', '2026-12-29')
    s = s.replace('12/30', '12/31').replace('12/29', '12/30').replace('12/28(月)', '12/29(火)')
    s = s.replace('1228', '1229')
    return s.replace('@@DIR@@', 'x1228')
for a, b in (('pick.py', 'pick.py'), ('material_1228.py', 'material_1229.py'), ('count_rest.py', 'count_rest.py'),
             ('rank_1228.py', 'rank_1229.py'), ('run_prep.py', 'run_prep.py'), ('audit_1228.py', 'audit_1229.py')):
    s = shift(io.open(S + a, encoding='utf-8').read())
    assert 'x1227' not in s and '2026-12-28' not in s and '1228' not in s.replace('x1228', ''), a
    compile(s, b, 'exec')
    io.open(D + b, 'w', encoding='utf-8').write(s)
    print(b, [l.strip() for l in s.splitlines() if '12/' in l or '2026-12' in l][:6])
r = subprocess.run([sys.executable, '-X', 'utf8', D + 'run_prep.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
print(r.returncode, r.stdout, r.stderr[-1500:])
print(io.open(D + 'prep.txt', encoding='utf-8').read())
