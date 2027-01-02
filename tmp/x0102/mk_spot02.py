# 1/2 の抜き打ち30件：昨日の道具を写して選ぶ（ぴあの読み直しは spot_pia.py）
import io, os, re, subprocess, sys
R = 'C:/Users/user/oshinavi/'
s = io.open(R + 'tmp/x0101/spot_sample.py', encoding='utf-8').read()
for a, b in (('x0101', 'x0102'), ('x1231', 'x0101'), ("'12/31', '1/1'", "'1/1', '1/2'"), ('2027-01-01', '2027-01-02'), ('1012027', '1022027')):
    assert a in s, a
    s = s.replace(a, b)
io.open(R + 'tmp/x0102/spot_sample.py', 'w', encoding='utf-8').write(s)
p = io.open(R + 'tmp/x0101/spot_pia.py', encoding='utf-8').read().replace('x0101', 'x0102')
io.open(R + 'tmp/x0102/spot_pia.py', 'w', encoding='utf-8').write(p)
os.makedirs(R + 'tmp/x0102/spot', exist_ok=True)
r = subprocess.run([sys.executable, '-X', 'utf8', R + 'tmp/x0102/spot_sample.py'], capture_output=True, text=True, encoding='utf-8'); print(r.stdout, r.stderr[-800:])
print(io.open(R + 'tmp/x0102/spot/brief.md', encoding='utf-8').read())
