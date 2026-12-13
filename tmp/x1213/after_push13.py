# -*- coding: utf-8 -*-
# 朝の push（push_am13）が終わってから新着の振り分け assign13 を回す（同じ index.html を書くので重ねない）
import io, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
D = 'tmp/x1213/'
env = dict(os.environ, PYTHONIOENCODING='utf-8')
while not os.path.exists(D + 'push_am13.done'):
    time.sleep(20)
# 🆕12/12 札の無い新着を係2人が名前で検索している＝merge_found の genre_found.json ができるまで待つ（長くても2時間）
_t0 = time.time()
while False and not os.path.exists(D + 'genre_found.json') and time.time() - _t0 < 7200:   # 12/13 は係を出していない＝待たない
    time.sleep(30)
r = subprocess.run([sys.executable, D + 'assign13.py'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
io.open(D + 'assign13_out.txt', 'w', encoding='utf-8').write('rc=%d\n%s\n--stderr--\n%s' % (r.returncode, r.stdout[-20000:], r.stderr[-3000:]))
io.open(D + 'after_push13.done', 'w').write(str(r.returncode))
