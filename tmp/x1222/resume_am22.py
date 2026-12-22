# -*- coding: utf-8 -*-
# 12/22 10:24 メモリ不足で朝の鎖が止められた（after_push22＝振り分けの番人の途中・index は未変更）→ 振り分けの段だけ回し直して am_seq22 を閉じる
import io, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
D = 'tmp/x1222/'
env = dict(os.environ, PYTHONIOENCODING='utf-8')
def W(m):
    io.open(D + 'am_seq22.txt', 'a', encoding='utf-8').write('%s %s\n' % (time.strftime('%H:%M:%S'), m))
W('after_push22.py 回し直し（10:24 メモリ不足で止められた）')
r = subprocess.run([sys.executable, D + 'after_push22.py'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
io.open(D + 'after_push22_out.txt', 'w', encoding='utf-8').write('rc=%d\n%s\n--stderr--\n%s' % (r.returncode, r.stdout[-20000:], r.stderr[-3000:]))
W('after_push22.py rc=%d' % r.returncode)
io.open(D + 'am_seq22.done', 'w').write('done')
W('おわり')
