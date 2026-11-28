# -*- coding: utf-8 -*-
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
s = io.open('index.html', encoding='utf-8', newline='').read()
E = C.load(s)
ids = {e['id'] for e in E}
out = io.open('tmp/x1128/spot/integrity.txt', 'w', encoding='utf-8')
out.write('件数 %d／CRCRLF %d／末尾 %r／52716 %s／25248 出演者 %s\n' % (len(E), s.count('\r\r\n'), s[-20:], 52716 in ids,
          [e.get('artist') for e in E if e['id'] == 25248]))
r = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace')
out.write('画面の番人 rc=%d %s\n' % (r.returncode, r.stdout[-400:]))
st = os.stat('index.html')
import time
out.write('index.html 最後に書いた時刻 %s\n' % time.strftime('%H:%M:%S', time.localtime(st.st_mtime)))
for f in ('tmp/vendor_sweep_daily.txt', 'logs/vendor_sweep_2026-11-28.md'):
    if os.path.exists(f):
        out.write('---- %s\n%s\n' % (f, io.open(f, encoding='utf-8', errors='replace').read()[-1200:]))
out.close()
print('ok')
