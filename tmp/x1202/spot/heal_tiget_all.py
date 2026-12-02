# -*- coding: utf-8 -*-
# 12/2 TIGET 全件の番人（食い違い 291・非公開 22）→ 鍵の中で heal_tiget --apply → 詰める → 番人で 0 を確かめる
#   → 画面の番人・HEAD比べ・CRCRLF → commit（夜の push）
import io, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1202/spot/'
LK = 'tmp/x1112/index.lock'
log = io.open(D + 'heal_tiget_all.txt', 'w', encoding='utf-8')
def run(a, keep=2500):
    exe = ['node'] if a[0].endswith('.js') else [sys.executable]
    r = subprocess.run(exe + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    log.write('%s === %s rc=%d\n%s\n%s\n' % (time.strftime('%H:%M:%S'), ' '.join(a)[:100], r.returncode, r.stdout.strip()[-keep:], r.stderr.strip()[-800:])); log.flush()
    return r
ids = sorted({int(x) for x in re.findall(r'(?:🚨|🔒) id=(\d+)', io.open('tmp/gate_tiget_report.txt', encoding='utf-8').read())})
log.write('対象 %d件\n' % len(ids))
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'heal_tiget_all1202'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
try:
    run(['tools/heal_tiget.py', '--apply'])
    run(['tools/compact_events.py', '--apply'])
finally:
    os.remove(LK)
import shutil
shutil.copy('tmp/heal_tiget_report.txt', D + 'heal_tiget_all_report.txt')
g = run(['tools/gate_tiget_slots.py', '--ids', ','.join(map(str, ids))])
shutil.copy('tmp/gate_tiget_report.txt', D + 'gate_tiget_after.txt')
r = run(['tools/gate_badge_render.js'])
hc = run(['tmp/heal_head_compare_1805.py'])
h = io.open('index.html', encoding='utf-8', newline='').read()
gone = {int(x) for x in re.findall(r'^id(\d+) ', hc.stdout, re.M)}
log.write('CRCRLF %d ／ HEAD比べで枠が消えた id %s\n' % (h.count('\r\r\n'), sorted(gone)))
log.close()
print('render', '描画失敗0' in r.stdout, 'gone', len(gone))
