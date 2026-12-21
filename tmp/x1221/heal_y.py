# -*- coding: utf-8 -*-
# 昨日 12/20 発売のぴあ（締切が入っていない枠）を heal --build（当てるのは鎖の後であたしが見てから）
import subprocess, sys, io, os
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1221/'
def run(args, out):
    r = subprocess.run([sys.executable] + args, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    io.open(D + out, 'w', encoding='utf-8').write('rc=%d\n%s\n%s' % (r.returncode, r.stdout, r.stderr[-3000:]))
run(['tmp/x0930/today_pia_ids.py', '2026-12-20'], 'y_ids.txt')
ids = io.open('tmp/x0930/today_pia_ids.txt', encoding='utf-8').read().strip()
io.open(D + 'heal_ids_in.txt', 'w', encoding='utf-8').write(ids)
if ids:
    run(['tools/heal_stale_deadlines.py', '--ids', ids, '--build'], 'heal_build.txt')
io.open(D + 'heal_y.done', 'w').write('done')
