# -*- coding: utf-8 -*-
# 総ざらい1本目 → 2本目（短い呼び名）→ 候補を build_pia_entries で読む。index.html には触らない
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
D = 'tmp/x1228/x/'
s = io.open(D + 'audit_1229.py', encoding='utf-8').read()
a = s.index('kws, skipped, seen = [], [], set()')
b = s.index("print('引く名前 %d")
t = s[:a] + '''kws = ['佐賀バルーナーズ', '京都ハンナリーズ', '三重県アンサンブルコンテスト', '三遊亭兼好', '桂文我', '入船亭扇兆', '林家染二', 'ザ・クロマニヨンズ', '高木フトシ', '大たまごっち展', 'にしむらゆうじ', 'わんちゃんわんわんねこにゃんにゃん', 'a flood of circle', 'Appare!', 'スプスラッシュ']
skipped = []
''' + s[b:]
t = t.replace('audit_1229', 'audit2_1229')
compile(t, 'a2', 'exec')
io.open(D + 'audit2_1229.py', 'w', encoding='utf-8').write(t)
m = io.open('tmp/x1227/x/miss1228.py', encoding='utf-8').read().replace('x1227', '@@').replace('1228', '1229').replace('@@', 'x1228')
compile(m, 'm', 'exec')
io.open(D + 'miss1229.py', 'w', encoding='utf-8').write(m)
for f in ('audit_1229.py', 'audit2_1229.py', 'miss1229.py'):
    r = subprocess.run([sys.executable, '-X', 'utf8', D + f], capture_output=True, text=True, encoding='utf-8', errors='replace')
    print('=====', f, r.returncode); print(r.stdout[-9000:], r.stderr[-1500:], flush=True)
