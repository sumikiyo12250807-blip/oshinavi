# -*- coding: utf-8 -*-
# 12/13 の切り抜き＝matome1212o/cut_tango.py（cut_ranch の写し＋背×幅の相乗平均）をさらに写す
#   引数 o＝お笑い（スカ）／p＝J-POP（ディスコ）。大きさ合わせの比を cut_a.txt に出す
import io, subprocess, sys
V = 'C:/Users/user/oshinavi/tmp/video/'
JOBS = {'o': ('matome1213o', 'cut_ska.py', "['ska_1213_1b', 'ska_1213_2b', 'ska_1213_3']"),
        'p': ('matome1213p', 'cut_disco.py', "['disco_1213_1', 'disco_1213_2', 'disco_1213_3']")}
d, name, fr = JOBS[sys.argv[1]]
s = io.open(V + 'matome1212o/cut_tango.py', encoding='utf-8').read()
s = s.replace('matome1212o', d).replace("['tango_1212_1b', 'tango_1212_2', 'tango_1212_3']", fr)
assert 'matome1212' not in s and 'tango_1212' not in s and 'rw0' in s
io.open(V + d + '/' + name, 'w', encoding='utf-8').write(s)
o = io.open(V + d + '/mk_cut.txt', 'w', encoding='utf-8')
r = subprocess.run([sys.executable, V + d + '/' + name, 'a'], capture_output=True, text=True, encoding='utf-8', errors='replace')
o.write('%s %s\n%s\n' % (r.returncode, r.stdout[-500:], r.stderr[-1500:]))
r = subprocess.run([sys.executable, V + 'matome1209p/look_contact.py', V + d + '/'], capture_output=True, text=True, encoding='utf-8', errors='replace')
o.write('%s %s\n%s\n' % (r.returncode, r.stdout[-300:], r.stderr[-600:]))
o.write(io.open(V + d + '/cut_a.txt', encoding='utf-8').read())
o.close()
