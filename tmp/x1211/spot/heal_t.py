# -*- coding: utf-8 -*-
# 12/11 抜き打ち：TIGET の4件（62996 締切の時刻・52089 立見の売切れ・62811/62762 出演者）を売り場から作り直す（鍵の中）→ 番人
import io, os, subprocess, sys, time
R = 'C:/Users/user/oshinavi/'
os.chdir(R)
IDS = '62996,52089,62811,62762'
LK = 'tmp/x1112/index.lock'
out = io.open('tmp/x1211/spot/heal_t.txt', 'w', encoding='utf-8')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
def run(a):
    r = subprocess.run([sys.executable] + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    out.write('%s rc=%d\n%s\n%s\n' % (a[0], r.returncode, r.stdout[-1500:], r.stderr[-600:])); out.flush()
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'spot1211_tiget'); os.close(fd); break
    except FileExistsError:
        time.sleep(5)
try:
    run(['tools/heal_tiget.py', '--ids', IDS, '--apply'])
finally:
    os.remove(LK)
out.write(io.open('tmp/heal_tiget_report.txt', encoding='utf-8').read()[-3000:] + '\n')
run(['tools/gate_tiget_slots.py', '--ids', IDS])
out.write(io.open('tmp/gate_tiget_report.txt', encoding='utf-8').read()[-2000:] + '\n')
out.close()
print('ok')
