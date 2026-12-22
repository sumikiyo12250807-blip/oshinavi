# -*- coding: utf-8 -*-
# 12/22 朝の鎖（1本ずつ）
import io, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
D = 'tmp/x1222/'
env = dict(os.environ, PYTHONIOENCODING='utf-8')
log = io.open(D + 'morning_chain.txt', 'a', encoding='utf-8')
def W(m):
    log.write(time.strftime('%H:%M:%S ') + m + '\n'); log.flush()
for f in ('morning_local.py', 'heal_y.py', 'parse_expired.py', 'agent_del/scan.py', 'del_apply.py'):
    if os.path.exists(D + f.replace('.py', '.ok')):
        W(f + ' 済み＝飛ばす'); continue
    W(f + ' 開始')
    r = subprocess.run([sys.executable, D + f], env=env, capture_output=True, text=True, encoding='utf-8', errors='replace')
    io.open(D + f.replace('/', '_').replace('.py', '_out.txt'), 'w', encoding='utf-8').write(r.stdout + '\n--stderr--\n' + r.stderr[-3000:])
    W(f + ' rc=%d' % r.returncode)
    io.open(D + f.replace('.py', '.ok'), 'w').write(str(r.returncode))
io.open(D + 'morning_chain.done', 'w').write('done')
W('おわり')
