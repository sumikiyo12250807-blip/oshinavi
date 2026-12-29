# 1/2 の SNS の材料の道具を 1/1 から写して回す（読むだけ）
import io, subprocess, sys
O, N = 'C:/Users/user/oshinavi/tmp/x1228/vid/', 'C:/Users/user/oshinavi/tmp/x1229/vid/'
s = io.open(O + 'sns_facts0101.py', encoding='utf-8').read()
s = s.replace('x1228/vid', 'x1229/vid').replace('0101', '0102').replace('2027-01-01', '2027-01-02').replace('1/1 の', '1/2 の')
assert '2027-01-02' in s and '0101' not in s
io.open(N + 'sns_facts0102.py', 'w', encoding='utf-8').write(s)
r = subprocess.run([sys.executable, '-X', 'utf8', N + 'sns_facts0102.py'], capture_output=True, text=True, encoding='utf-8')
print(r.returncode, r.stdout[:14000], r.stderr[-600:])
