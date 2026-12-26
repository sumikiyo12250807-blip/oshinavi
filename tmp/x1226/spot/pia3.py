# -*- coding: utf-8 -*-
# 抜き打ちのぴあの分：昼の便のぴあが終わるのを待つ → 38740 RRR・68505 エリック・カール展の枠を取り直し／38740・5193・68489 の出演者
#  → 番人 → commit → fixes26.done（昼の便の push が動く）。13:50 を過ぎたら待つのをやめる（push は自動で進む）
import io, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
D = 'tmp/x1226/spot/'; LK = 'tmp/x1112/index.lock'; LOG = D + 'pia3.txt'
def W(s):
    io.open(LOG, 'a', encoding='utf-8').write(time.strftime('%H:%M:%S ') + s + '\n')
def run(a, n=900):
    c = ['node'] + a if a[0].endswith('.js') else [sys.executable, '-X', 'utf8'] + a
    r = subprocess.run(c, capture_output=True, text=True, encoding='utf-8', errors='replace')
    W('=== %s rc %d\n%s%s' % (' '.join(a)[:120], r.returncode, r.stdout[-n:], r.stderr[-300:])); return r
io.open(LOG, 'w').close()
while '今日発売 照合' not in io.open('tmp/x1226/noon26.txt', encoding='utf-8').read():
    if time.strftime('%H:%M') >= '13:48':
        W('時間切れ＝ぴあが空かない'); sys.exit(1)
    time.sleep(5)
IDS = '38740,68505'
run(['tools/heal_stale_deadlines.py', '--ids', IDS, '--build'])
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'spot_pia'); os.close(fd); break
    except FileExistsError:
        time.sleep(3)
try:
    t = run(['tools/heal_stale_deadlines.py', '--apply', '--ids', IDS], 1500).stdout
    if '🛡️' in t:
        b = re.findall(r'^\s+id=(\d+)', t.split('🛡️', 1)[1].split('🚨', 1)[0], re.M)
        io.open('tmp/heal_blocked_hold_1805.txt', 'w', encoding='utf-8').write(','.join(b))
        run(['tools/heal_union_stale.py', '--ids-src', '--apply'])
finally:
    os.remove(LK)
run(['tools/refetch_artist.py', '--ids', '38740,5193,68489', '--apply', '--lock', LK], 1500)
run(['tools/reconcile_pia.py', '--ids', IDS + ',5193,68489'], 1500)
W('おわり')
