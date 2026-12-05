# -*- coding: utf-8 -*-
# 12/5 記事の候補を作る：x1204/art04/cands.py の写し（発売 12/6〜12/9・最後の締切 12/23 以降）
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
s = io.open('tmp/x1204/art04/cands.py', encoding='utf-8').read()
s = s.replace('x1204/art04', 'x1205/art05').replace("'2026-12-05' <= (t.get('startDate') or '') <= '2026-12-08'", "'2026-12-06' <= (t.get('startDate') or '') <= '2026-12-09'")
s = s.replace("if last < '2026-12-22'", "if last < '2026-12-23'").replace('# 12/4 記事の候補：12/4〜12/7', '# 12/5 記事の候補：12/6〜12/9')
io.open('tmp/x1205/art05/cands.py', 'w', encoding='utf-8').write(s)
r = subprocess.run([sys.executable, 'tmp/x1205/art05/cands.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
io.open('tmp/x1205/art05/mk.txt', 'w', encoding='utf-8').write('rc=%d\n%s\n%s' % (r.returncode, r.stdout, r.stderr[-2000:]))
