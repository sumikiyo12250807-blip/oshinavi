# 12/30 の抜き打ち30件：昨日の道具を写して選ぶ
import io, subprocess, sys
R = 'C:/Users/user/oshinavi/'
s = io.open(R + 'tmp/x1229/spot_sample.py', encoding='utf-8').read()
s = s.replace("R + 'tmp/x1228/spot/brief.md'", "R + 'tmp/x1229/spot/brief.md'").replace(".replace('x1228', 'x1229').replace('12/28', '12/29')", ".replace('x1229', 'x1230').replace('12/29', '12/30')")
s = s.replace('12292026', '12302026').replace("T = '2026-12-29'; D = R + 'tmp/x1229/spot/'", "T = '2026-12-30'; D = R + 'tmp/x1230/spot/'").replace('13:27 までに', '13:28 までに')
assert '12302026' in s and "x1230/spot/'" in s
io.open(R + 'tmp/x1230/spot_sample.py', 'w', encoding='utf-8').write(s)
r = subprocess.run([sys.executable, '-X', 'utf8', R + 'tmp/x1230/spot_sample.py'], capture_output=True, text=True, encoding='utf-8'); print(r.stdout, r.stderr[-800:])
print(io.open(R + 'tmp/x1230/spot/brief.md', encoding='utf-8').read())
