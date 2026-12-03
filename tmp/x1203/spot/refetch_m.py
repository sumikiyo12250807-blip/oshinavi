# -*- coding: utf-8 -*-
# 12/3 M に出た33枚の出演者を売り場から取り直す下見（書かない）
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
L = io.open('tmp/x1203/spot/scan_m.txt', encoding='utf-8').read().splitlines()
ids = [x for x in L if x and x[0].isdigit() and ',' in x][0]
r = subprocess.run([sys.executable, 'tools/refetch_artist.py', '--ids', ids], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
io.open('tmp/x1203/spot/refetch_m.txt', 'w', encoding='utf-8').write(r.stdout + r.stderr)
print('rc', r.returncode)
