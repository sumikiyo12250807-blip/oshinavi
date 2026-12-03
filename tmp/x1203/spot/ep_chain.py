# -*- coding: utf-8 -*-
# 12/3 抜き打ち 49921 尾崎裕哉：reconcile_eplus --ids → fix_eplus_fails（下見 / 引数 apply で当てる）
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
ids = sys.argv[1]
apply = len(sys.argv) > 2 and sys.argv[2] == 'apply'
D = 'tmp/x1203/spot/'
r = subprocess.run([sys.executable, 'tools/reconcile_eplus.py', '--ids', ids], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
io.open(D + 'ep_rec.txt', 'w', encoding='utf-8').write(r.stdout + r.stderr)
a = [sys.executable, 'tools/fix_eplus_fails.py', D + 'ep_rec.txt'] + (['--apply'] if apply else [])
LK = 'tmp/x1112/index.lock'
if apply:
    import time
    while True:
        try:
            fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'ep_chain'); os.close(fd); break
        except FileExistsError:
            time.sleep(10)
try:
    f = subprocess.run(a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
finally:
    if apply:
        os.remove(LK)
io.open(D + 'ep_fix.txt', 'w', encoding='utf-8').write(f.stdout + f.stderr)
print('rec rc', r.returncode, 'fix rc', f.returncode)
