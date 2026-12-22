# -*- coding: utf-8 -*-
# 12/26 まとめ：字幕の塊 → render1226.py を作る → 止め絵（o・p）→ 試し動画2本（1本ずつ・重い道具は同時に回さない）
import subprocess, sys, io, os, shutil
X = 'C:/Users/user/oshinavi/tmp/x1222/vid/'
V = 'C:/Users/user/oshinavi/tmp/video/'
env = dict(os.environ, PYTHONIOENCODING='utf-8')
log = io.open(X + 'go1226.txt', 'w', encoding='utf-8')
def run(a):
    r = subprocess.run([sys.executable] + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    log.write('=== %s rc %d\n%s\n%s\n' % (' '.join(a)[-60:], r.returncode, r.stdout[-300:], r.stderr[-1500:])); log.flush()
    return r.returncode
for k in 'op':
    assert os.path.exists(V + 'matome1226%s/song.mp3' % k), k
run([X + 'mk_chunks1226.py'])
run([V + 'mk_render1226.py'])
ok = run([V + 'render1226.py', 'o', 'still']) == 0 and run([V + 'render1226.py', 'p', 'still']) == 0
if ok and (len(sys.argv) < 2 or sys.argv[1] != 'still'):
    for k, n in (('o', 'owarai'), ('p', 'jpop')):
        run([V + 'render1226.py', k, 'board'])
        t = V + 'matome1226%s/trial.mp4' % k
        if os.path.exists(t):
            shutil.copy(t, 'C:/Users/user/Downloads/trial_1226_%s.mp4' % n)
            log.write('写した %s\n' % n)
log.write('おわり\n'); log.close()
