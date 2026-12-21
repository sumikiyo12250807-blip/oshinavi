# -*- coding: utf-8 -*-
# 12/25 まとめ：J-POP の歌詞の行「チキン ガーリック ステーキ 兵庫」が横にはみ出した（render の番人）→ 2行に分けた
#  → chunks を作り直す → J-POP の止め絵 → 試し動画2本（1本ずつ）。メモリ不足で止められたので重い道具は1本ずつ
import subprocess, sys, io, os, shutil
X = 'C:/Users/user/oshinavi/tmp/x1221/vid/'
V = 'C:/Users/user/oshinavi/tmp/video/'
env = dict(os.environ, PYTHONIOENCODING='utf-8')
log = io.open(X + 'go1225b.txt', 'w', encoding='utf-8')
def run(a):
    r = subprocess.run([sys.executable] + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    log.write('=== %s rc %d\n%s\n%s\n' % (' '.join(a)[-60:], r.returncode, r.stdout[-300:], r.stderr[-800:])); log.flush()
    return r.returncode
run([X + 'mk_chunks1225.py'])
run([V + 'mk_render1225.py'])
if run([V + 'render1225.py', 'p', 'still']) == 0:
    for k, n in (('o', 'owarai'), ('p', 'jpop')):
        run([V + 'render1225.py', k, 'board'])
        t = V + 'matome1225%s/trial.mp4' % k
        if os.path.exists(t):
            shutil.copy(t, 'C:/Users/user/Downloads/trial_1225_%s.mp4' % n)
            log.write('写した %s\n' % n)
log.write('おわり\n'); log.close()
