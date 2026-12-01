# -*- coding: utf-8 -*-
# 中止の取りこぼし 7674 CAT POWER（大阪 12/17）・3891 THE MODS（福岡 12/5）を、直した pia_soldout_sweep で外す
#   今日の見直しの記録（logs/pia_sweep_2026-12-01.md）は別名で守って戻す・この回の記録は _cancel.md
import io, os, re, shutil, subprocess, sys, time
R = 'C:/Users/user/oshinavi/'
os.chdir(R)
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1201/'
LK = 'tmp/x1112/index.lock'
LOG = 'logs/pia_sweep_2026-12-01.md'
SAVE = 'logs/pia_sweep_2026-12-01_keep.md'
out = io.open(D + 'cancel_fix.txt', 'w', encoding='utf-8')
def run(a):
    exe = ['node'] if a[0].endswith('.js') else [sys.executable]
    r = subprocess.run(exe + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    out.write('=== %s rc=%d\n%s\n%s\n' % (' '.join(a)[:90], r.returncode, r.stdout[-2500:], r.stderr[-1200:])); out.flush()
    return r.stdout
shutil.copy2(LOG, SAVE)
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'cancel_fix'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    run(['tools/pia_soldout_sweep.py', '--ids', '7674,3891', '--apply'])
    run(['tools/compact_events.py', '--apply'])
finally:
    os.remove(LK)
shutil.copy2(LOG, 'logs/pia_sweep_2026-12-01_cancel.md')
shutil.move(SAVE, LOG)
s = io.open('logs/pia_sweep_2026-12-01_cancel.md', encoding='utf-8').read()
out.write(s.split('## 🚫', 1)[1].split('\n## ', 1)[0] if '## 🚫' in s else '🚫 の欄なし\n')
hc = run(['tmp/heal_head_compare_1805.py'])
rd = run(['tools/gate_badge_render.js'])
h = io.open('index.html', encoding='utf-8', newline='').read()
out.write('CRCRLF %d\n' % h.count('\r\r\n'))
out.close()
print('ok')
