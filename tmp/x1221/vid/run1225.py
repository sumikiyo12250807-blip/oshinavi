# -*- coding: utf-8 -*-
# 12/24 まとめ2本：字幕の発売の行 → 背景 → render1225.py を作る → 止め絵（still）を2本ずつ（1本ずつ回す＝メモリ）
import io, json, subprocess, sys, os
V = 'C:/Users/user/oshinavi/tmp/video/'
X = 'C:/Users/user/oshinavi/tmp/x1221/vid/'
log = io.open(X + 'run1225.txt', 'w', encoding='utf-8')
def run(a, env=None):
    r = subprocess.run([sys.executable] + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    log.write('=== %s rc %d\n%s\n%s\n' % (' '.join(a)[-80:], r.returncode, r.stdout[-600:], r.stderr[-1500:])); log.flush()
    return r.returncode
for k, f in (('o', 'rows1225_owarai.json'), ('p', 'rows1225_jpop.json')):
    rows = json.load(io.open(X + f, encoding='utf-8'))
    io.open(V + 'matome1225%s/rows_pick.json' % k, 'w', encoding='utf-8').write(json.dumps({'rows': rows, 'more': 0}, ensure_ascii=False))
    log.write('rows %s %d\n' % (k, len(rows)))
for k in ('o', 'p'):
    run([X + 'mk_bg1225.py', k])
run([V + 'mk_render1225.py'])
env = dict(os.environ, PYTHONIOENCODING='utf-8')
for k in ('o', 'p'):
    run([V + 'render1225.py', k, 'still'], env)
log.write('おわり\n'); log.close()
