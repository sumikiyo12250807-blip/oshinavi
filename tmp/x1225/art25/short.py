# -*- coding: utf-8 -*-
import io
for l in io.open('C:/Users/user/oshinavi/tmp/x1225/art25/cands.txt', encoding='utf-8').read().splitlines()[1:]:
    c = l.split('\t')
    if 'tiget' in c[9] and int(c[8][1:]) < 3:
        continue
    print(c[1], c[2][:18], '|', c[3][:34], c[4][7:], c[5], c[6][7:], c[7][7:], c[8], c[9].split('/')[2].split('.')[-2] if '//' in c[9] else '')
