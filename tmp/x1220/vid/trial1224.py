# -*- coding: utf-8 -*-
# 12/24：のどの線を直した render1224.py を作り直す → 試しの動画（board＝小さい trial.mp4）を2本・1本ずつ → Downloads に写す
import io, subprocess, sys, os, shutil
V = 'C:/Users/user/oshinavi/tmp/video/'
X = 'C:/Users/user/oshinavi/tmp/x1220/vid/'
log = io.open(X + 'trial1224.txt', 'w', encoding='utf-8')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
def run(a):
    r = subprocess.run([sys.executable] + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    log.write('=== %s rc %d\n%s\n%s\n' % (' '.join(a)[-60:], r.returncode, r.stdout[-400:], r.stderr[-1500:])); log.flush()
run([V + 'mk_render1224.py'])
for k, n in (('o', 'owarai'), ('p', 'jpop')):
    run([V + 'render1224.py', k, 'board'])
    t = V + 'matome1224%s/trial.mp4' % k
    if os.path.exists(t):
        shutil.copy(t, 'C:/Users/user/Downloads/trial_1224_%s.mp4' % n)
        log.write('写した %s\n' % n)
log.write('おわり\n'); log.close()
