# 1/3 発売の X 3本の材料づくり：きのうの道具を日付だけ替えて写し、順に回す（読むだけ・X は開かない）
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
S, D = 'tmp/x0101/x/', 'tmp/x0102/x/'
os.makedirs(D + 'post', exist_ok=True)
rd = lambda p: io.open(p, encoding='utf-8').read()
def mv(s):
    for a, b in (('2027-01-04', '2027-01-05'), ('2027-01-03', '2027-01-04'), ('2027-01-02', '2027-01-03'), ('1/2(土)', '1/3(日)'), ('x0101/x', 'x0102/x'), ('_0102', '_0103')): s = s.replace(a, b)
    return s
T = {'pick.py': 'pick.py', 'material_0102.py': 'material_0103.py', 'count_rest.py': 'count_rest.py', 'rank_0102.py': 'rank_0103.py', 'audit_0102.py': 'audit_0103.py', 'cards.py': 'cards.py', 'noemail.py': 'noemail.py'}
for a, b in T.items():
    s = mv(rd(S + a)); assert '2027-01-02' not in s and 'x0101/x' not in s, a
    compile(s, b, 'exec'); io.open(D + b, 'w', encoding='utf-8').write(s)
for a in (['pick.py', '2027-01-03'], ['material_0103.py'], ['count_rest.py'], ['rank_0103.py']):
    r = subprocess.run([sys.executable, '-X', 'utf8', D + a[0]] + a[1:], capture_output=True, text=True, encoding='utf-8', errors='replace')
    print('===', a[0], r.returncode, r.stdout[-1500:], r.stderr[-800:])
