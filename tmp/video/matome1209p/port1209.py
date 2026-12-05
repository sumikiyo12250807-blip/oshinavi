# -*- coding: utf-8 -*-
# 12/9 の2本：拍の測りと文字起こしの道具を 1208p から写して、J-POP・お笑いの順に回す（裏で1本）
import io, subprocess, sys
V = 'C:/Users/user/oshinavi/tmp/video/'
log = io.open(V + 'matome1209p/port1209.txt', 'w', encoding='utf-8')
for k in ('p', 'o'):
    D = V + 'matome1209%s/' % k
    for t in ('tempo_check.py', 'transcribe2.py'):
        s = io.open(V + 'matome1208p/' + t, encoding='utf-8').read().replace('matome1208p', 'matome1209' + k)
        io.open(D + t, 'w', encoding='utf-8').write(s)
        r = subprocess.run([sys.executable, D + t], capture_output=True, text=True, encoding='utf-8', errors='replace')
        log.write('%s %s rc=%s\n%s\n%s\n' % (k, t, r.returncode, r.stdout[-600:], r.stderr[-400:]))
        log.flush()
log.write('おわり\n')
log.close()
