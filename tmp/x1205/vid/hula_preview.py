# -*- coding: utf-8 -*-
# フラ5人を1人ずつ切り出し（もやを消す）→ 夕焼けの背景に「左右から入って交差する途中」の1コマを重ねた見本と、5人の並びの見本を1枚のページに
import io, base64
from PIL import Image
import numpy as np
D = 'C:/Users/user/oshinavi/tmp/video/matome1209p/'
src = Image.open(D + 'hula5.png').convert('RGBA')
a = np.array(src)
al = a[:, :, 3].astype(int)
al[al < 10] = 0
al[al >= 240] = 255
a[:, :, 3] = al
clean = Image.fromarray(a)
runs = [(68, 477), (534, 897), (927, 1318), (1341, 1727), (1787, 2161)]
figs = []
for i, (x0, x1) in enumerate(runs):
    f = clean.crop((x0 - 4, 40, x1 + 4, 680))
    f = f.crop(f.getbbox())
    f.save(D + 'hula_%d.png' % (i + 1))
    figs.append(f)
bg = Image.open(D + 'hawaii_f090.png').convert('RGBA')
W, H = bg.size
def put(img, f, cx, by, hgt, flip=False):
    s = hgt / f.height
    g = f.resize((int(f.width * s), hgt), Image.LANCZOS)
    if flip: g = g.transpose(Image.FLIP_LEFT_RIGHT)
    img.alpha_composite(g, (int(cx - g.width / 2), int(by - hgt)))
# 交差の途中：奥の列（左から来る3人・小さめ）と手前の列（右から来る2人・大きめ）
fr = bg.copy()
for cx, i in ((W * 0.80, 0), (W * 0.50, 2), (W * 0.20, 4)):
    put(fr, figs[i], cx, H * 0.83, 210)
for cx, i in ((W * 0.35, 1), (W * 0.65, 3)):
    put(fr, figs[i], cx, H * 0.975, 260, flip=True)
fr.convert('RGB').save(D + 'hula_cross_preview.jpg', quality=88)
row = Image.new('RGBA', (sum(f.width for f in figs) + 40 * 6, max(f.height for f in figs) + 40), (40, 40, 48, 255))
x = 40
for f in figs:
    row.alpha_composite(f, (x, 20)); x += f.width + 40
row = row.convert('RGB'); row.thumbnail((1400, 600)); row.save(D + 'hula_row_preview.jpg', quality=88)
def b64(p): return base64.b64encode(open(p, 'rb').read()).decode()
html = '''<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>フラの姐さん 見本</title>
<style>body{margin:0;background:#1d1b22;color:#f3eee6;font-family:sans-serif;padding:14px;line-height:1.7}img{max-width:100%;border-radius:10px;display:block;margin:8px auto}h2{font-size:17px;margin:18px 0 4px}p{font-size:15px;margin:4px 0}</style></head><body>
<h2>チャッピーが描いたフラの姐さん5人（背景は透明）</h2>
<img src="data:image/jpeg;base64,''' + b64(D + 'hula_row_preview.jpg') + '''">
<h2>動画での動きの見本（交差する途中の1コマ）</h2>
<p>奥の列の3人は左から、手前の列の2人は右から、フラを踊りながら入ってきて、まん中ですれ違うわ。奥と手前に分けるので、すれ違っても体は重ならないの。</p>
<img style="max-width:420px" src="data:image/jpeg;base64,''' + b64(D + 'hula_cross_preview.jpg') + '''">
</body></html>'''
io.open('C:/Users/user/oshinavi/tmp/x1205/vid/hula_preview.html', 'w', encoding='utf-8').write(html)
print('ok', W, H)
