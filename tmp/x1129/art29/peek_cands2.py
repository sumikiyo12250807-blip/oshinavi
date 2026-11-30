# -*- coding: utf-8 -*-
# 候補のうち 12/2・12/3 発売の分と、なんば本公演（同じ形の行）以外を出す
import io, sys
sys.stdout.reconfigure(encoding='utf-8')
L = io.open('C:/Users/user/oshinavi/tmp/x1129/art29/cands.txt', encoding='utf-8').read().splitlines()[1:]
n = 0
for l in L:
    c = l.split('\t')
    if len(c) < 10:
        continue
    if c[6][2:] < '2026-12-02' or c[3].startswith('本公演'):
        continue
    n += 1
    print(c[1], c[5], c[6][2:], c[7][2:], c[8], '|', c[2][:28], '|', c[3][:40], '|', c[4][2:], '|', c[9][:60])
print('件', n, '／全', len(L))
