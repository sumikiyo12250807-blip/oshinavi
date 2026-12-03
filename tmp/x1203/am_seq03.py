# -*- coding: utf-8 -*-
# 12/3 朝：朝の鎖（morning_chain.done）を待ってから 1本ずつ＝apply03（削除→ヒールを当てる）→ td_fix03（TicketDive）→ ep_started03（e+）→ pool_fix03（新着の吉本・出演者）→ push_am03（朝の push）→ after_push03（振り分け）
#  待っている間は何も叩かない（重い道具に数えない）。前の段が落ちても push まで進む（push_am03 の prepush が止める行を見る）
import io, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
D = 'tmp/x1203/'
env = dict(os.environ, PYTHONIOENCODING='utf-8')
log = io.open(D + 'am_seq03.txt', 'a', encoding='utf-8')
def W(m):
    log.write(time.strftime('%H:%M:%S ') + m + '\n'); log.flush()
W('morning_chain.done を待つ')
while not os.path.exists(D + 'morning_chain.done'):
    time.sleep(15)
for f in ('apply03.py', 'ep_started03.py', 'pool_fix03.py', 'push_am03.py', 'after_push03.py'):
    W(f + ' 開始')
    r = subprocess.run([sys.executable, D + f], env=env, capture_output=True, text=True, encoding='utf-8', errors='replace')
    io.open(D + f.replace('.py', '_out.txt'), 'w', encoding='utf-8').write('rc=%d\n%s\n--stderr--\n%s' % (r.returncode, r.stdout[-20000:], r.stderr[-3000:]))
    W(f + ' rc=%d' % r.returncode)
    if f == 'pool_fix03.py' and not os.path.exists(D + 'pool_fix03.done'):
        io.open(D + 'pool_fix03.done', 'w').write('seq')   # push_am03 が待ちっぱなしにならないように
io.open(D + 'am_seq03.done', 'w').write('done')
W('おわり')
