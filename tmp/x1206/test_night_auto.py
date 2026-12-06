# -*- coding: utf-8 -*-
# tools/mk_night_auto.py の試し：今夜の分を別の置き場に作り、手で作った tmp/x1206 の道具と1字ずつ比べる（違いは push の文だけのはず）
import io, os, subprocess, sys, difflib
R = 'C:/Users/user/oshinavi/'
O = R + 'tmp/x1206/auto_try/'
os.makedirs(O, exist_ok=True)
r = subprocess.run([sys.executable, '-X', 'utf8', R + 'tools/mk_night_auto.py', '--out', O], capture_output=True, text=True, encoding='utf-8')
print(r.stdout[-1500:], r.stderr[-800:])
for f in sorted(os.listdir(O)):
    a = io.open(R + 'tmp/x1206/' + f, encoding='utf-8').read().splitlines()
    b = io.open(O + f, encoding='utf-8').read().splitlines()
    d = [l for l in difflib.unified_diff(a, b, lineterm='', n=0) if l[:1] in '+-' and not l.startswith(('+++', '---'))]
    print(f, '同じ' if not d else '違い %d行' % len(d))
    for l in d[:4]:
        print('   ', l[:160])
