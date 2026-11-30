# -*- coding: utf-8 -*-
# 候補174件を短く（id・ジャンル・発売日・締切・枠・名前の頭）
import io, sys
sys.stdout.reconfigure(encoding='utf-8')
for l in io.open('C:/Users/user/oshinavi/tmp/x1129/art29/cands.txt', encoding='utf-8').read().splitlines()[1:]:
    c = l.split('\t')
    if len(c) < 10:
        continue
    print(c[1], c[5], c[6][2:], c[7][2:], c[8], '|', c[2][:28], '|', c[3][:40], '|', c[4][2:])
