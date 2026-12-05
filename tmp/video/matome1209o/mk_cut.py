# -*- coding: utf-8 -*-
# matome1208p/cut_xmas.py を写して、12/9 お笑い ランウェイの姐さん5人（歩き 1＝右足を踏み出す・2＝すれ違い・3＝左足を踏み出す）用に
import io, subprocess, sys
V = 'C:/Users/user/oshinavi/tmp/video/'
s = io.open(V + 'matome1208p/cut_xmas.py', encoding='utf-8').read()
s = s.replace("matome1208p", "matome1209o")
s = s.replace("['xmas_1208_1b', 'xmas_1208_2d', 'xmas_1208_3c']", "['runway_f1b_1209', 'runway_f2_1209', 'runway_f3b_1209']")
s = s.replace("box[3] >= 1023", "box[3] >= A.shape[0] - 1").replace("box[2] >= 1535", "box[2] >= A.shape[1] - 1")
assert 'matome1208' not in s and 'xmas_1208' not in s and '1023' not in s
io.open(V + 'matome1209o/cut_runway.py', 'w', encoding='utf-8').write(s)
r = subprocess.run([sys.executable, V + 'matome1209o/cut_runway.py', 'a'], capture_output=True, text=True, encoding='utf-8', errors='replace')
print(r.returncode, r.stdout[-500:], r.stderr[-1500:])
subprocess.run([sys.executable, V + 'matome1209p/look_contact.py', V + 'matome1209o/'])
