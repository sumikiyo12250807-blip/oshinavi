# -*- coding: utf-8 -*-
# 発売日を過ぎたのに締切も売り切れの印も無いぴあのカード → mark_soldout（予定枚数終了と出ている分だけ印）。鍵の中
import io, json, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
G = json.load(io.open('tmp/x1226/nodeadline.json')); LK = 'tmp/x1112/index.lock'; LOG = 'tmp/x1226/ms_old.txt'
ids = sorted(set(G['t.pia.jp'] + G['www.amazon.co.jp']) - {52442, 69966})
io.open(LOG, 'w').close()
for i in range(0, len(ids), 15):
    while True:
        try:
            fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'ms_old'); os.close(fd); break
        except FileExistsError:
            time.sleep(2)
    try:
        r = subprocess.run([sys.executable, '-X', 'utf8', 'tools/mark_soldout.py', '--ids', ','.join(map(str, ids[i:i + 15])), '--apply'], capture_output=True, text=True, encoding='utf-8', errors='replace')
        io.open(LOG, 'a', encoding='utf-8').write(r.stdout + r.stderr[-500:] + '\n')
    finally:
        os.remove(LK)
    time.sleep(3)
io.open(LOG, 'a', encoding='utf-8').write('おわり\n')
