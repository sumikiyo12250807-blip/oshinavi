# -*- coding: utf-8 -*-
# 最近の commit ごとに index.html の行数・カード数・枠数を数える（詰めた形か広げた形か・中身が減っていないか）
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
out = io.open('tmp/x1129/chk_idx_lines.txt', 'w', encoding='utf-8')
revs = subprocess.run(['git', 'log', '--format=%h %s', '-8'], capture_output=True).stdout.decode('utf-8').splitlines()
for line in revs:
    h = line.split(' ', 1)[0]
    s = subprocess.run(['git', 'show', h + ':index.html'], capture_output=True).stdout.decode('utf-8')
    E = C.load(s)
    nt = sum(len(e.get('tickets') or []) for e in E)
    out.write('%s 行 %d カード %d 枠 %d ｜ %s\n' % (h, s.count('\n'), len(E), nt, line[13:60]))
s = io.open('index.html', encoding='utf-8', newline='').read()
E = C.load(s)
out.write('いま 行 %d カード %d 枠 %d\n' % (s.count('\n'), len(E), sum(len(e.get('tickets') or []) for e in E)))
out.close()
print('ok')
