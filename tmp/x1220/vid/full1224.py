# -*- coding: utf-8 -*-
# 12/24 まとめ2本の書き出し（大きい版＋X 用の小さい版）を先に作っておく（すちこの OK 待ちのあいだ・直しが出たら作り直す）
#  J-POP の見出しは「J-POP」（この日はアイドルの行が無い＝SNS の文・表紙と同じ）
import io, subprocess, sys, os, shutil, glob
V = 'C:/Users/user/oshinavi/tmp/video/'
X = 'C:/Users/user/oshinavi/tmp/x1220/vid/'
log = io.open(X + 'full1224.txt', 'w', encoding='utf-8')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
def run(a):
    r = subprocess.run([sys.executable] + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    log.write('=== %s rc %d\n%s\n%s\n' % (' '.join(a)[-60:], r.returncode, r.stdout[-300:], r.stderr[-1200:])); log.flush()
run([V + 'mk_render1224.py'])
for k in 'op':
    run([V + 'render1224.py', k, 'full'])
for f in glob.glob('C:/Users/user/Downloads/oshinavi_1224_*_matome*.mp4'):
    log.write('%s %d\n' % (os.path.basename(f), os.path.getsize(f)))
log.write('おわり\n'); log.close()
