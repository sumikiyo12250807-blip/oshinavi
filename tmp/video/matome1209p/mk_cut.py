# -*- coding: utf-8 -*-
# matome1208p/cut_xmas.py（3コマを1人ずつ切り抜く・いちばん新しい形）を写して、
#  12/9 J-POP フラの姐さん5人（1コマ目 hula5・2コマ目 hula_f2b_1209・3コマ目 hula_f3_1209）用に
#  端の判定は絵の大きさから（2172x724 など横長の絵）
#  使い方：python mk_cut.py → poses/a<n>_<k>.png・poses/anchor_a.json・contact_a<n>.png
import io, shutil, subprocess, sys
V = 'C:/Users/user/oshinavi/tmp/video/'
shutil.copy(V + 'matome1209p/hula5.png', 'C:/Users/user/Downloads/hula_f1_1209.png')
s = io.open(V + 'matome1208p/cut_xmas.py', encoding='utf-8').read()
s = s.replace("matome1208p", "matome1209p")
s = s.replace("['xmas_1208_1b', 'xmas_1208_2d', 'xmas_1208_3c']", "['hula_f1_1209', 'hula_f2b_1209', 'hula_f3_1209']")
s = s.replace("box[3] >= 1023", "box[3] >= A.shape[0] - 1").replace("box[2] >= 1535", "box[2] >= A.shape[1] - 1")
assert 'matome1208' not in s and 'xmas_1208' not in s and '1023' not in s
io.open(V + 'matome1209p/cut_hula.py', 'w', encoding='utf-8').write(s)
r = subprocess.run([sys.executable, V + 'matome1209p/cut_hula.py', 'a'], capture_output=True, text=True, encoding='utf-8', errors='replace')
print(r.returncode, r.stdout[-1500:], r.stderr[-1500:])
print(io.open(V + 'matome1209p/cut_a.txt', encoding='utf-8').read())
