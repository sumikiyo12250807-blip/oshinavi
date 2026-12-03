# -*- coding: utf-8 -*-
# 12/3 23:43 番人：未push・公開の最終更新・鎖の進み・鍵
import io, os, re, subprocess, urllib.request
os.chdir('C:/Users/user/oshinavi')
o = []
r = subprocess.run(['git', 'log', '--oneline', 'origin/main..HEAD'], capture_output=True, text=True, encoding='utf-8', errors='replace')
o.append('未push:\n' + (r.stdout.strip() or '(なし)'))
r = subprocess.run(['git', 'log', '--oneline', '-8'], capture_output=True, text=True, encoding='utf-8', errors='replace')
o.append('最近:\n' + r.stdout.strip())
for f in ['push_pm03.txt', 'night_1203.txt', 'night_chain03.txt']:
    p = 'tmp/x1203/' + f
    if os.path.exists(p):
        s = io.open(p, encoding='utf-8', errors='replace').read()
        o.append('== %s (%d字)\n%s' % (f, len(s), s[-1500:]))
    else:
        o.append('== %s 無し' % f)
o.append('鍵: %s' % os.path.exists('tmp/x1112/index.lock'))
loc = re.search(r'最終更新[^<]{0,40}', io.open('index.html', encoding='utf-8').read())
o.append('手元の最終更新: %s' % (loc.group(0) if loc else None))
try:
    h = urllib.request.urlopen(urllib.request.Request('https://oshinavi.jp/', headers={'User-Agent': 'Mozilla/5.0'}), timeout=60).read().decode('utf-8', 'replace')
    m = re.search(r'最終更新[^<]{0,40}', h)
    o.append('公開の最終更新: %s' % (m.group(0) if m else None))
except Exception as e:
    o.append('公開 読めず %r' % e)
io.open('tmp/x1203/watch2343.txt', 'w', encoding='utf-8').write('\n'.join(o))
print('ok')
