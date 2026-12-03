# -*- coding: utf-8 -*-
# 12/3 gate_fields M に足した「別の回の公演名」の決まりで、どのカードが鳴るか（振り分け済み）
import io, os, sys
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
import gate_fields as GF
E = C.load(io.open('index.html', encoding='utf-8', newline='').read())
OK = GF._artist_ok()
o = io.open('tmp/x1203/spot/scan_m.txt', 'w', encoding='utf-8')
ids = []
for e in E:
    a, nm = (e.get('artist') or '').strip(), (e.get('name') or '').strip()
    if a == nm or '／' in a:
        continue
    k = 0
    while k < min(len(a), len(nm)) and a[k] == nm[k]:
        k += 1
    if k >= 10 and GF.artist_looks_like_title(e, OK):
        ids.append(e['id'])
        o.write('%d %s ｜ 出演=%s ｜ 公演名=%s\n' % (e['id'], e.get('genre'), a, nm))
o.write(','.join(map(str, ids)) + '\n件数 %d\n' % len(ids))
o.close()
print(len(ids))
