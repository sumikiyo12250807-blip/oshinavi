# -*- coding: utf-8 -*-
# 12/14 朝：独立の scan の日付が昨日（12/13）のまま写っていた＝今日の日付で scan をやり直し → del_run（一致した分だけ消す・鍵の中）
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1214/'
o = io.open(D + 'del_redo14.txt', 'w', encoding='utf-8')
r = subprocess.run([sys.executable, D + 'agent_del/scan.py'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
o.write('scan rc=%d\n%s\n%s\n' % (r.returncode, r.stdout[-800:], r.stderr[-800:]))
r = subprocess.run([sys.executable, D + 'del_apply.py'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
o.write('下見\n' + '\n'.join(r.stdout.splitlines()[:1]) + '\n')
o.flush()
r = subprocess.run([sys.executable, D + 'del_run.py'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
o.write('del_run rc=%d\n' % r.returncode)
o.write(io.open(D + 'del_run.txt', encoding='utf-8').read())
o.close()
print('ok')
