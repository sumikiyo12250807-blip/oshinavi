# -*- coding: utf-8 -*-
# noon13.txt の新しい行を1行ずつ出す（おわりで抜ける）
import io, os, sys, time
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', line_buffering=True)
p = 'C:/Users/user/oshinavi/tmp/x1213/noon13.txt'
seen = len(io.open(p, encoding='utf-8').read().splitlines()) if os.path.exists(p) else 0
while True:
    if os.path.exists(p):
        L = io.open(p, encoding='utf-8').read().splitlines()
        for l in L[seen:]:
            if any(k in l for k in ('今日発売', '番人', 'HEAD', 'prepush', 'push', '公開', '🚨', 'commit', 'おわり', '抜け', '組', 'Traceback')):
                print(l)
        seen = len(L)
        if any('おわり' in l for l in L):
            break
    time.sleep(20)
