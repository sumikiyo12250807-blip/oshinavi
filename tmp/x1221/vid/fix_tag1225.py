# -*- coding: utf-8 -*-
# finish1225 が # の行の最後に足した #oshinavi を外す（ページの道具が行の頭に足すので二重になる）→ ページを作り直す
import io, subprocess, sys
sys.stdout.reconfigure(encoding='utf-8')
X = 'C:/Users/user/oshinavi/tmp/x1221/vid/'
t = io.open(X + 'sns_1225.txt', encoding='utf-8').read()
t = '\n'.join(l[:-len(' #oshinavi')] if l.startswith('#') and l.endswith(' #oshinavi') else l for l in t.split('\n'))
io.open(X + 'sns_1225.txt', 'w', encoding='utf-8').write(t)
for f in ('sns_page1225.py', 'pub_sns1225.py'):
    r = subprocess.run([sys.executable, X + f], capture_output=True, text=True, encoding='utf-8', errors='replace')
    print(f, r.returncode, r.stdout[-100:], r.stderr[-400:])
h = io.open(X + 'sns1225pub/index.html', encoding='utf-8').read()
print('oshinavi', h.count('#oshinavi'), '2分02秒' in h, '1分21秒' in h, h.count('data:image/jpeg'))
