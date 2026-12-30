# 12/31 発売の X 3本の予約の道具を写して作るだけ（X は開かない）
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
rd = lambda p: io.open(p, encoding='utf-8').read()
def wr(p, s): compile(s, p, 'exec'); io.open(p, 'w', encoding='utf-8').write(s)
S, X = 'tmp/x1229/x/', 'tmp/x1230/x/'
s = rd(S + 'mk_sched_go.py').replace('matome1230x', 'matome1231x').replace('oshinavi_1230_', 'oshinavi_1231_').replace('x1229', 'x1230').replace('12/30 発売', '12/31 発売')
assert 'x1229' not in s and 'matome1231x' in s and 'oshinavi_1231_' in s
wr(X + 'mk_sched_go.py', s); wr(X + 'mkjs.py', rd(S + 'mkjs.py').replace('x1229', 'x1230'))
print(s)
q = subprocess.run([sys.executable, '-X', 'utf8', X + 'mk_sched_go.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
print('rc', q.returncode, q.stdout[-1500:], q.stderr[-1500:]); print(rd(X + 'mk_sched.txt')[-1500:])
print(subprocess.run(['git', 'log', '-1', '--format=%h %s'], capture_output=True, text=True, encoding='utf-8').stdout)
