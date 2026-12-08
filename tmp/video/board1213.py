# -*- coding: utf-8 -*-
# 12/13 の2本の止め絵5枚（引数 o か p・1本ずつ）
import io, subprocess, sys
V = 'C:/Users/user/oshinavi/tmp/video/'
k = sys.argv[1]
log = io.open(V + 'board1213_%s.txt' % k, 'w', encoding='utf-8')
r = subprocess.run([sys.executable, V + 'render1213.py', k, 'board'], capture_output=True, text=True, encoding='utf-8', errors='replace')
log.write('%s rc=%s\n%s\n%s\n' % (k, r.returncode, r.stdout[-500:], r.stderr[-2500:]))
log.write('おわり\n')
log.close()
