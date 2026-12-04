# -*- coding: utf-8 -*-
# 直した2本を含めて5本の検品をかけ直す → recheck.txt
import io, subprocess, sys, glob, os
R = 'C:/Users/user/oshinavi/'
X = R + 'tmp/x1204/x/'
env = dict(os.environ, PYTHONIOENCODING='utf-8')
o = io.open(X + 'recheck.txt', 'w', encoding='utf-8')
for f in sorted(glob.glob(X + 'post/*.txt')):
    r = subprocess.run([sys.executable, R + 'tools/x_check.py', f], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    o.write('## %s rc=%d\n%s\n' % (os.path.basename(f), r.returncode, (r.stdout + r.stderr).strip()[-600:]))
r = subprocess.run([sys.executable, R + 'tools/x_qlink.py', '--check', X + 'post/*.txt'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
o.write('## qlink rc=%d\n%s\n' % (r.returncode, (r.stdout + r.stderr).strip()[-600:]))
o.close()
print('ok')
