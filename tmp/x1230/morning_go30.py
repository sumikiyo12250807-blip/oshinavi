# -*- coding: utf-8 -*-
# 12/30 朝の便の親（「おはよう」で1本だけ裏で起こす＝python -X utf8 tmp/x1230/morning_go30.py）。push はしない（commit だけ）
#  ① 印 morning_go30.started を作る（rest29 はこれと after_push30.done を見て待つ）・2回目は起きない
#  ② ぴあを読む夜の段（night_onsale29・zero_night29）と楽天の段が終わるのを待つ（同じ売り場を2本同時に叩かない）→ morning_chain
#  ③ 吉本（night_fany29）は鎖だと e+ の後ろ＝昼近くになる → まだなら先に回して印を付ける（鎖は印を見て飛ばす・12/29 朝の fany_first29 と同じ）
#  ④ am_seq30（削除とぴあの締切を当てる → e+ → 新着の直し → commit → 振り分け assign30）
import io, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D, N = 'tmp/x1230/', 'tmp/x1229/'
try:
    fd = os.open(D + 'morning_go30.started', os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.close(fd)
except FileExistsError:
    print('もう起こしてある＝何もしない'); sys.exit(0)
log = io.open(D + 'morning_go30.txt', 'a', encoding='utf-8')
def W(m):
    log.write(time.strftime('%H:%M:%S ') + m + '\n'); log.flush()
def wait(names):
    W('待つ ' + ' '.join(names))
    while not (all(os.path.exists(N + x) for x in names) or os.path.exists(N + 'night_chain29.done')):
        time.sleep(20)
def go(f):
    W(f + ' 開始')
    r = subprocess.run([sys.executable, f], env=env)
    W(f + ' rc=%d' % r.returncode)
    return r.returncode
wait(['night_onsale29.cdone', 'zero_night29.cdone', 'night_extra29_rakuten.cdone'])
go(D + 'morning_chain.py')
cd = N + 'night_fany29.cdone'
if not os.path.exists(cd) and 'night_fany29.py 開始' not in io.open(N + 'night_chain29.txt', encoding='utf-8').read():
    rc = go(N + 'night_fany29.py')
    io.open(cd, 'w').write(str(rc))
wait(['night_fany29.cdone'])
go(D + 'am_seq30.py')
if not os.path.exists(N + 'rest29_all.cdone'):
    W('rest29 all 開始')
    r = subprocess.run([sys.executable, N + 'rest29.py', 'all'], env=env)
    W('rest29 all rc=%d' % r.returncode)
    io.open(N + 'rest29_all.cdone', 'w').write(str(r.returncode))
W('おわり')
