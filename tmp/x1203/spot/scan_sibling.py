# -*- coding: utf-8 -*-
# 12/3 抜き打ち 55461＝出演者の欄が「同じ催しの別の回の公演名」（公演名と頭が長く同じ・名前の区切り無し）を数える
import io, os, sys
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
E = C.load(io.open('index.html', encoding='utf-8', newline='').read())
o = io.open('tmp/x1203/spot/scan_sibling.txt', 'w', encoding='utf-8')
n = 0
for e in E:
    a, nm = (e.get('artist') or '').strip(), (e.get('name') or '').strip()
    if not a or a == nm or '／' in a or len(a) < 15:
        continue
    k = 0
    while k < min(len(a), len(nm)) and a[k] == nm[k]:
        k += 1
    if k >= 10 and k < len(a) and k < len(nm) and len(a[k:].strip()) >= 3:
        n += 1
        o.write('%d %s ｜ 出演=%s ｜ 公演名=%s\n' % (e['id'], e.get('genre'), a, nm))
o.write('件数 %d\n' % n)
o.close()
print(n)
