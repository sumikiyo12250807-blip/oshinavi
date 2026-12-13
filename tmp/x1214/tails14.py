# -*- coding: utf-8 -*-
# 朝の鎖の各段の記録の終わりを読む（読むだけ）。python tmp/x1214/tails14.py a.txt,b.txt [行数]
import io, os, sys
os.chdir('C:/Users/user/oshinavi/tmp/x1214')
n = int(sys.argv[2]) if len(sys.argv) > 2 else 6
for f in sys.argv[1].split(','):
    print('=====', f)
    if os.path.exists(f):
        L = [l for l in io.open(f, encoding='utf-8', errors='replace').read().splitlines() if l.strip()]
        print('\n'.join(l[:300] for l in L[-n:]))
    else:
        print('(無い)')
