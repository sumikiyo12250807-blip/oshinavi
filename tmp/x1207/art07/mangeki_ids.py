# -*- coding: utf-8 -*-
# 12/7 夜 12/6 の記事 mangeki の watch＝peek の mangeki で公演日 12/26 以降のカード（いまの index.html にあるかも見る）
import io, re
P = 'C:/Users/user/oshinavi/'
lines = io.open(P + 'tmp/x1206/art06/peek.txt', encoding='utf-8').read().splitlines()
idx = io.open(P + 'index.html', encoding='utf-8').read()
out, sec = [], None
for l in lines:
    if l.startswith('#####'):
        sec = l.split()[1]; continue
    if sec != 'mangeki' or not re.match(r'^\d+ \|', l):
        continue
    f = [x.strip() for x in l.split('|')]
    if f[5][:10] >= '2026-12-26':
        alive = bool(re.search(r'"id":\s*%s[,}]' % f[0], idx))
        out.append((f[5], f[0], f[4], alive))
out.sort()
w = io.open(P + 'tmp/x1207/art07/mangeki_ids.txt', 'w', encoding='utf-8')
for o in out:
    w.write('%s %s %s %s\n' % o)
w.write('ids=' + ','.join(o[1] for o in out if o[3]) + '\n')
w.write('ない=' + ','.join(o[1] for o in out if not o[3]) + '\n')
w.close()
print(len(out))
