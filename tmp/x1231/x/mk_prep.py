# 1/1 発売の X 3本の材料づくり：きのうの道具を日付だけ替えて写し、順に回す（読むだけ・X は開かない）
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
S, D = 'tmp/x1230/x/', 'tmp/x1231/x/'
os.makedirs(D + 'post', exist_ok=True)
rd = lambda p: io.open(p, encoding='utf-8').read()
def mv(s):
    for a, b in (('2027-01-02', '2027-01-03'), ('2027-01-01', '2027-01-02'), ('2026-12-31', '2027-01-01'), ('12/31(木)', '1/1(金)'), ('x1230/x', 'x1231/x'), ('_1231', '_0101')): s = s.replace(a, b)
    return s
T = {'pick.py': 'pick.py', 'material_1231.py': 'material_0101.py', 'count_rest.py': 'count_rest.py', 'rank_1231.py': 'rank_0101.py', 'audit_1231.py': 'audit_0101.py', 'cards.py': 'cards.py', 'noemail.py': 'noemail.py'}
for a, b in T.items():
    s = mv(rd(S + a)); assert '2026-12-31' not in s and 'x1230/x' not in s, a
    compile(s, b, 'exec'); io.open(D + b, 'w', encoding='utf-8').write(s)
for a in (['pick.py', '2027-01-01'], ['material_0101.py'], ['count_rest.py'], ['rank_0101.py']):
    r = subprocess.run([sys.executable, '-X', 'utf8', D + a[0]] + a[1:], capture_output=True, text=True, encoding='utf-8', errors='replace')
    print('===', a[0], r.returncode, r.stdout[-1500:], r.stderr[-800:])
print(rd(D + 'material_0101.md'))
print(rd(D + 'rank_0101.txt')[:3500])
