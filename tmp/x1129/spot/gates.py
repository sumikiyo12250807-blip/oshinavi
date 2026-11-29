# -*- coding: utf-8 -*-
# 抜き打ちの直しのあと：gate_fields（欄の番人）・gate_badge_render（画面の番人）を回して結果を書く
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
out = io.open('tmp/x1129/spot/gates.txt', 'w', encoding='utf-8')
for a in ([sys.executable, 'tools/gate_fields.py'], ['node', 'tools/gate_badge_render.js']):
    r = subprocess.run(a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    out.write('$ %s rc=%d\n%s\n%s\n\n' % (' '.join(a), r.returncode, r.stdout[-2500:], r.stderr[-400:]))
out.close()
print('ok')
