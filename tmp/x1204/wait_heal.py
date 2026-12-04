# -*- coding: utf-8 -*-
# heal_full.py（PID 14572）が終わるまで待つ。tasklist で PID を見る
import io, os, time, subprocess
p = 'C:/Users/user/oshinavi/tmp/x1204/heal_full.txt'
while True:
    t = io.open(p, encoding='utf-8').read() if os.path.exists(p) else ''
    if 'ok=' in t:
        print('heal_full end: ' + t.strip().splitlines()[-1].encode('ascii', 'replace').decode()); break
    r = subprocess.run(['tasklist', '/FI', 'PID eq 14572', '/NH'], capture_output=True, text=True, errors='replace')
    if '14572' not in r.stdout:
        print('heal_full process gone (no ok=)'); break
    time.sleep(60)
