# -*- coding: utf-8 -*-
# 12/13 朝：朝の鎖（morning_chain.done）を待ってから 1本ずつ＝apply13（削除→ヒールを当てる）→ td_fix13（TicketDive）→ ep_started13（e+）→ pool_fix13（新着の吉本・出演者）→ push_am13（朝の push）→ after_push13（振り分け）
#  待っている間は何も叩かない（重い道具に数えない）。前の段が落ちても push まで進む（push_am13 の prepush が止める行を見る）
import io, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
D = 'tmp/x1213/'
env = dict(os.environ, PYTHONIOENCODING='utf-8')
log = io.open(D + 'am_seq13.txt', 'a', encoding='utf-8')
def W(m):
    log.write(time.strftime('%H:%M:%S ') + m + '\n'); log.flush()
W('morning_chain.done を待つ')
while not os.path.exists(D + 'morning_chain.done'):
    time.sleep(15)
for f in ('apply13.py', 'ep_started13.py', 'pool_fix13.py', 'push_am13.py', 'after_push13.py'):
    W(f + ' 開始')
    r = subprocess.run([sys.executable, D + f], env=env, capture_output=True, text=True, encoding='utf-8', errors='replace')
    io.open(D + f.replace('.py', '_out.txt'), 'w', encoding='utf-8').write('rc=%d\n%s\n--stderr--\n%s' % (r.returncode, r.stdout[-20000:], r.stderr[-3000:]))
    W(f + ' rc=%d' % r.returncode)
    if f == 'pool_fix13.py' and not os.path.exists(D + 'pool_fix13.done'):
        io.open(D + 'pool_fix13.done', 'w').write('seq')   # push_am13 が待ちっぱなしにならないように
io.open(D + 'am_seq13.done', 'w').write('done')
W('おわり')
