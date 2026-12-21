# -*- coding: utf-8 -*-
# 12/21 朝：朝の鎖（morning_chain.done）を待ってから 1本ずつ＝apply21（削除→ヒールを当てる）→ td_fix13（TicketDive）→ ep_started21（e+）→ pool_fix21（新着の吉本・出演者）→ push_am21（朝の push）→ after_push21（振り分け）
#  待っている間は何も叩かない（重い道具に数えない）。前の段が落ちても push まで進む（push_am21 の prepush が止める行を見る）
import io, os, subprocess, sys, time
import os as _o, sys as _s
if _o.path.exists('C:/Users/user/oshinavi/tmp/x1221/q2_started_am_seq21') and 'q2' not in _s.argv:
    print('別の列で回した＝飛ばす'); _s.exit(0)
os.chdir('C:/Users/user/oshinavi')
D = 'tmp/x1221/'
env = dict(os.environ, PYTHONIOENCODING='utf-8')
log = io.open(D + 'am_seq21.txt', 'a', encoding='utf-8')
def W(m):
    log.write(time.strftime('%H:%M:%S ') + m + '\n'); log.flush()
W('morning_chain.done を待つ')
while not os.path.exists(D + 'morning_chain.done'):
    time.sleep(15)
for f in ('apply21.py', 'ep_started21.py', 'pool_fix21.py', 'push_am21.py', 'after_push21.py'):
    if f == 'apply21.py' and os.path.exists(D + 'apply21.done'):   # 06:2x に先に回した（削除とぴあのヒール＝e+・FANY を叩かない）
        W(f + ' 済み＝飛ばす'); continue
    W(f + ' 開始')
    r = subprocess.run([sys.executable, D + f], env=env, capture_output=True, text=True, encoding='utf-8', errors='replace')
    io.open(D + f.replace('.py', '_out.txt'), 'w', encoding='utf-8').write('rc=%d\n%s\n--stderr--\n%s' % (r.returncode, r.stdout[-20000:], r.stderr[-3000:]))
    W(f + ' rc=%d' % r.returncode)
    if f == 'pool_fix21.py' and not os.path.exists(D + 'pool_fix21.done'):
        io.open(D + 'pool_fix21.done', 'w').write('seq')   # push_am21 が待ちっぱなしにならないように
io.open(D + 'am_seq21.done', 'w').write('done')
W('おわり')
