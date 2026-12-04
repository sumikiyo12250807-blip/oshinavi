# -*- coding: utf-8 -*-
# 12/8 J-POP：サンタの姐さん（3コマ）とツリーを切り抜く
#  santa_1208_1.png＝左がサンタ（手を振る）・右がツリーとプレゼント／santa_1208_23.png＝左がサンタ2（手を振る）・右がサンタ3（袋のプレゼント・ウインク）
#  2つのかたまりの間のいちばん空いた縦の列で左右に分け、透明でない所で切り詰める（元のαのまま）
#  → poses/s1_1..3.png・poses/tree.png・poses/anchor_s.json（[足もとの中心 x, 高さ, 幅]）・contact_s.png
import io, json
import numpy as np
from PIL import Image
D = 'C:/Users/user/oshinavi/tmp/video/matome1208p/'
DL = 'C:/Users/user/Downloads/'

def split(p):
    im = Image.open(p).convert('RGBA')
    a = np.asarray(im)[:, :, 3]
    col = (a > 40).sum(axis=0)
    w = im.width
    lo, hi = int(w * 0.3), int(w * 0.7)
    cut = lo + int(np.argmin(col[lo:hi]))
    out = []
    for x0, x1 in ((0, cut), (cut, w)):
        part = im.crop((x0, 0, x1, im.height))
        bb = Image.fromarray((np.asarray(part)[:, :, 3] > 40).astype(np.uint8) * 255).getbbox()
        part = part.crop((max(0, bb[0] - 6), max(0, bb[1] - 6), min(part.width, bb[2] + 6), min(part.height, bb[3] + 2)))
        out.append(part)
    return out, cut, int(col[cut])

anc = {}
(s1, tree), c1, v1 = split(DL + 'santa_1208_1.png')
(s2, s3), c2, v2 = split(DL + 'santa_1208_23.png')
print('分けた列', c1, v1, c2, v2)
for k, im in ((1, s1), (2, s2), (3, s3)):
    im.save(D + 'poses/s1_%d.png' % k)
    a = np.asarray(im)[:, :, 3]
    feet = np.where(a[-40:].max(axis=0) > 40)[0]
    anc['1_%d' % k] = [float((feet.min() + feet.max()) / 2), im.height, im.width]
tree.save(D + 'poses/tree.png')
anc['tree'] = [tree.width / 2, tree.height, tree.width]
json.dump(anc, io.open(D + 'poses/anchor_s.json', 'w', encoding='utf-8'))
print(anc)
H = 600
ims = [s1, s2, s3, tree]
sc = [H / i.height for i in ims]
sheet = Image.new('RGBA', (sum(int(i.width * s) for i, s in zip(ims, sc)) + 40 * 5, H + 40), (16, 30, 50, 255))
x = 20
for i, s in zip(ims, sc):
    r = i.resize((int(i.width * s), H))
    sheet.alpha_composite(r, (x, 20)); x += r.width + 40
sheet.convert('RGB').save(D + 'contact_s.png')
