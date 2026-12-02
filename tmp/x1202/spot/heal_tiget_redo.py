# -*- coding: utf-8 -*-
# 12/2 名前の当て方（見出しの順番）を直したあと、さっき作り直した 118件をもう一度作り直す
#   → 詰める → 番人 → 取り違えていた 16973・17211 を目で見る分を書き出す → 画面の番人・HEAD比べ
import io, os, re, subprocess, sys, time, shutil
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1202/spot/'
LK = 'tmp/x1112/index.lock'
log = io.open(D + 'heal_tiget_redo.txt', 'w', encoding='utf-8')
def run(a, keep=2500):
    exe = ['node'] if a[0].endswith('.js') else [sys.executable]
    r = subprocess.run(exe + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    log.write('%s === %s rc=%d\n%s\n%s\n' % (time.strftime('%H:%M:%S'), ' '.join(a)[:100], r.returncode, r.stdout.strip()[-keep:], r.stderr.strip()[-800:])); log.flush()
    return r
ids = sorted({int(x) for x in re.findall(r'^■ id=(\d+)', io.open(D + 'heal_tiget_all_report.txt', encoding='utf-8').read(), re.M)})
log.write('対象 %d件\n' % len(ids))
a = ','.join(map(str, ids))
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'heal_tiget_redo1202'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
try:
    run(['tools/heal_tiget.py', '--ids', a, '--apply'])
    run(['tools/compact_events.py', '--apply'])
finally:
    os.remove(LK)
shutil.copy('tmp/heal_tiget_report.txt', D + 'heal_tiget_redo_report.txt')
run(['tools/gate_tiget_slots.py', '--ids', a])
shutil.copy('tmp/gate_tiget_report.txt', D + 'gate_tiget_redo.txt')
run(['tools/gate_badge_render.js'])
run(['tmp/heal_head_compare_1805.py'], keep=20000)
log.close()
print('done')
