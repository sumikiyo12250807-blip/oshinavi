# -*- coding: utf-8 -*-
# 12/19 記事の独立FC：グレン・ミラー（46162 ツアー・39996 かつしか）と LINDBERG（2194・60583・61360・61814）を
#   ぴあの今の受付で取り直す（heal --ids：鍵の中で build → apply・止まった分は足し算・HEAD比べ・compact）→ reconcile_pia --ids → 画面の番人
import io, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1219/art19/'
LK = 'tmp/x1112/index.lock'
IDS = '46162,39996,2194,60583,61360,61814'
log = io.open(D + 'heal_art.txt', 'a', encoding='utf-8')
def W(m):
    log.write(time.strftime('%H:%M:%S ') + m + '\n'); log.flush()
def run(a, out):
    exe = ['node'] if a[0].endswith('.js') else [sys.executable]
    r = subprocess.run(exe + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    t = r.stdout + '\n' + r.stderr
    io.open(D + out, 'w', encoding='utf-8').write('rc=%d\n%s' % (r.returncode, t))
    W('=== %s rc %d' % (' '.join(a)[:90], r.returncode))
    return t
def lock(tag):
    while True:
        try:
            fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, tag.encode()); os.close(fd); return
        except FileExistsError:
            time.sleep(15)
def unlock():
    if os.path.exists(LK):
        os.remove(LK)
W('開始 ' + IDS)
lock('heal_art19')
try:
    run(['tools/heal_stale_deadlines.py', '--ids', IDS, '--build'], 'ha_build.txt')
    t = run(['tools/heal_stale_deadlines.py', '--apply', '--ids', IDS], 'ha_apply.txt')
    if '🛡️' in t:
        blk = t.split('🛡️', 1)[1].split('🚨', 1)[0]
        b = re.findall(r'^\s+id=(\d+)', blk, re.M)
        if b:
            io.open('tmp/heal_blocked_hold_1805.txt', 'w', encoding='utf-8').write(','.join(b))
            W('止まった %s' % b)
            run(['tools/heal_union_stale.py', '--ids-src', '--apply'], 'ha_union.txt')
    hc = run(['tmp/heal_head_compare_1805.py'], 'ha_hc.txt')
    W('HEAD比べ %s' % (hc.strip().splitlines()[-1] if hc.strip() else '?'))
    run(['tools/compact_events.py', '--apply'], 'ha_compact.txt')
finally:
    unlock()
t = run(['tools/reconcile_pia.py', '--ids', IDS], 'ha_rec.txt')
m = re.search(r'集計: (.+?) ===', t)
W('照合 %s' % (m.group(1) if m else '?'))
t = run(['tools/gate_badge_render.js'], 'ha_render.txt')
W('画面の番人 %s' % ('描画失敗0' if '描画失敗0' in t else '🚨'))
W('おわり')
