# -*- coding: utf-8 -*-
# matome1208o/cut_paris.py（3コマを1人ずつ切り抜く）を写して、宇宙を飛ぶ姐さん5人（space_1207_1・2_clean・3c＝もやを消した版）用に
import io, subprocess, sys
D = 'C:/Users/user/oshinavi/tmp/video/matome1207x/'
s = io.open('C:/Users/user/oshinavi/tmp/video/matome1208o/cut_paris.py', encoding='utf-8').read()
s = s.replace("D = 'C:/Users/user/oshinavi/tmp/video/matome1208o/'", "D = '%s'" % D)
s = s.replace("['paris_1208_1', 'paris_1208_2', 'paris_1208_3']", "['space_1207_1', 'space_1207_2_clean', 'space_1207_3c']")
assert 'matome1208o' not in s and 'paris_1208' not in s
io.open(D + 'cut_space.py', 'w', encoding='utf-8').write(s)
r = subprocess.run([sys.executable, D + 'cut_space.py', 'a'], capture_output=True, text=True, encoding='utf-8', errors='replace')
print(r.returncode, r.stdout[-1500:], r.stderr[-1500:])
