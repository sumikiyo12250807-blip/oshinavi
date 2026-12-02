# -*- coding: utf-8 -*-
# oshinavi を作業場所にして道具を1本回す：python run.py <出力名> <道具> [引数...]
import os, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
out = 'tmp/x1202/spot/' + sys.argv[1]
r = subprocess.run([sys.executable] + sys.argv[2:], stdout=open(out, 'w', encoding='utf-8'), stderr=subprocess.STDOUT,
                   env=dict(os.environ, PYTHONIOENCODING='utf-8'))
print('exit', r.returncode)
