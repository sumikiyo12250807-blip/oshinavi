# -*- coding: utf-8 -*-
# 宿の横長ボタンの絵から「会場近くのホテルを探す」の焼き込み文字だけ消す（右のホテルの絵と矢印は残す）
#  ＝文字はページの側（HTML）で「◯◯の近く・M月D日のホテルの空き状況を見る」と会場・日付ごとに重ねる（12/19 すちこの案）
import os
from PIL import Image
os.chdir('C:/Users/user/oshinavi')
base = Image.open('img/btn_hotel_wide.png').convert('RGBA')
W, H = base.size
px = base.load()
Y0, Y1 = 10, H - 10
col = []
for y in range(H):
    rs = [px[x, y] for x in range(40, 56)]
    col.append(tuple(sum(c[i] for c in rs) // len(rs) for i in range(4)))
im = base.copy()
p = im.load()
for x in range(36, 738):
    for y in range(Y0, Y1):
        p[x, y] = col[y]
out = 'tmp/x1219/hotel/btn_hotel_wide_blank.png'
im.quantize(256).save(out, optimize=True)
print(out, os.path.getsize(out), W, H)
