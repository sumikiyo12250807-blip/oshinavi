# -*- coding: utf-8 -*-
# 番人 M に新しく鳴った41件の出演者を売り場から取り直す（下見を書いてから鍵を取って書く）
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
ids = io.open('tmp/x1129/spot/m_new.txt', encoding='utf-8').read().strip()
r = subprocess.run([sys.executable, 'tools/refetch_artist.py', '--ids', ids, '--apply', '--lock', 'tmp/x1112/index.lock'],
                   capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
io.open('tmp/x1129/spot/m_refetch.txt', 'w', encoding='utf-8').write('rc=%d\n%s\n%s' % (r.returncode, r.stdout, r.stderr[-800:]))
print('ok')
