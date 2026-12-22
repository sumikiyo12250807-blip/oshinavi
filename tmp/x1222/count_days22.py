# -*- coding: utf-8 -*-
# 日ごとの index.html のカード数（振り分け済み）と新着の数を、push した版（origin の履歴）と今の版で数える
import io, subprocess, sys, os
sys.stdout.reconfigure(encoding='utf-8')
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
def count(text):
    s, e, E = C.locate(text)
    new = sum(1 for x in E if x.get('genre') == 'new')
    return len(E) - new, new
out = []
log = subprocess.run(['git', 'log', '--since=2026-12-16', '--format=%H %ci %s', '--', 'index.html'], capture_output=True, text=True, encoding='utf-8').stdout.splitlines()
seen = set()
for l in log:
    h, d, t = l.split(' ', 3)[0], l.split(' ')[1] + ' ' + l.split(' ')[2][:5], l.split(' ', 4)[-1]
    if 'push' not in t:
        continue
    key = t[:12]
    if key in seen:
        continue
    seen.add(key)
    txt = subprocess.run(['git', 'show', h + ':index.html'], capture_output=True, text=True, encoding='utf-8', errors='replace').stdout
    c, n = count(txt)
    out.append('%s %s カード %d 新着 %d ｜ %s' % (d, h[:8], c, n, t[:60]))
c, n = count(io.open('index.html', encoding='utf-8', newline='').read())
out.append('今の手元 カード %d 新着 %d' % (c, n))
io.open('tmp/x1222/count_days22.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('\n'.join(out))
