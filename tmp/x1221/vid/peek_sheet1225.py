# -*- coding: utf-8 -*-
# peek/ の見本を1枚の一覧にまとめる（o・p べつ）
import glob, os
from PIL import Image
P = 'C:/Users/user/oshinavi/tmp/x1221/vid/peek/'
for k in 'op':
    L = sorted(f for f in glob.glob(P + k + '_*.png'))
    S = Image.new('RGB', (1080, 380 * ((len(L) + 1) // 2)), 'white')
    for i, f in enumerate(L):
        S.paste(Image.open(f), ((i % 2) * 540, (i // 2) * 380))
    S.save(P + 'sheet_' + k + '.png')
    print(k, len(L))
