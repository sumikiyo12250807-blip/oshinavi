# -*- coding: utf-8 -*-
# 12/9 朝 メモリ不足で裏の2本（夜通しの鎖・朝の振り分け）が止められた＝止まった所を見る（読むだけ）
import io, os, subprocess, time
R = 'C:/Users/user/oshinavi/'
o = io.open(R + 'tmp/x1209/look_killed.txt', 'w', encoding='utf-8')
o.write('今 %s\n' % time.strftime('%H:%M:%S'))
for p in ('.git/index.lock', 'index.html.lock', '.claude/state/index_html.lock'):
    o.write('%s %s\n' % (p, os.path.exists(R + p)))
for d in ('.claude/state',):
    for f in os.listdir(R + d):
        if 'lock' in f.lower():
            o.write('鍵 %s/%s\n' % (d, f))
r = subprocess.run(['git', 'status', '--short', 'index.html', 'artist'], cwd=R, capture_output=True, text=True, encoding='utf-8', errors='replace')
o.write('git index.html:\n%s\n' % r.stdout[:800])
r = subprocess.run(['git', 'log', '--oneline', '-3'], cwd=R, capture_output=True, text=True, encoding='utf-8', errors='replace')
o.write(r.stdout + '\n')
for f in ('tmp/x1209/nassign09/log.txt', 'tmp/x1208/night_chain08.txt'):
    s = io.open(R + f, encoding='utf-8', errors='replace').read().splitlines()
    o.write('== %s\n%s\n' % (f, '\n'.join(x[:300] for x in s[-4:])))
o.write('index.html 更新 %s\n' % time.strftime('%H:%M:%S', time.localtime(os.path.getmtime(R + 'index.html'))))
o.close()
