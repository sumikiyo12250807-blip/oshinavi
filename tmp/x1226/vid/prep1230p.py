# 影（J-POP 12/30）の絵の下ごしらえ：あごの先にだけ薄い水色（肌の色の所だけ）→ tmp/x1226/vid/pics/p_sNN_q.png ＋ 見比べ用 chin1230p.jpg
#  CH＝絵ごとの (あごの x, y, 大きさ)。後ろ姿・遠い絵・顔が写らない絵は NOFACE に入れる（どちらにも無い絵は止まる）
import os, sys, io
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
D = 'C:/Users/user/Downloads/kage_jpop_1230_'; X = 'C:/Users/user/oshinavi/tmp/x1226/vid/'; O = X + 'pics/'
os.makedirs(O, exist_ok=True)
CH = {'s01_q': (625, 304, 11), 's01_q2': (616, 318, 11), 's01_q3': (614, 319, 11), 's04_q': (330, 481, 12), 's04_q2': (330, 481, 12), 's04_q3': (330, 483, 12), 's05_q': (764, 346, 9), 's05_q2': (764, 346, 9), 's05_q3': (764, 346, 9), 's06_q': (536, 344, 9), 's06_q2': (536, 344, 9), 's06_q3': (536, 344, 9), 's08_q': (624, 320, 11), 's08_q2': (624, 322, 11), 's08_q3': (616, 322, 11)}
NOFACE = {'s03_q', 's03_q2', 's03_q3', 's02_q', 's02_q2', 's02_q3', 's07_q', 's07_q2', 's07_q3'}
W = 300; tiles = []; wait = []; done = []
for s in ['s%02d' % i for i in range(1, 9)]:
    for k in ('q', 'q2', 'q3'):
        n = s + '_' + k; f = D + n + '.png'
        if n == 's08_q': f = D + 'mihon2.png'
        if n == 's06_q2': f = D + 's06r_q2.png'
        if not os.path.exists(f): wait.append(n + ' 絵がまだ'); continue
        if n not in CH and n not in NOFACE: wait.append(n + ' あごの場所がまだ'); continue
        im = Image.open(f).convert('RGB')
        if im.size != (1248, 832): im = im.resize((1248, 832), Image.LANCZOS)
        if n in ('s08_q2', 's08_q3'):          # あごの先のほかに広がった水色を肌の色へ戻す
            a = np.asarray(im, float).copy(); b = a[272:336, 565:685]; R, B = b[..., 0], b[..., 2]; lu = b.mean(2)
            w = np.clip((lu - 165) / 25, 0, 1) * np.clip((62 - (R - B)) / 30, 0, 1)
            w = np.asarray(Image.fromarray((w * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2)), float)[..., None] / 255
            b[:] = b * (1 - w) + np.array([250, 212, 180.]) * (lu / 216)[..., None] * w; im = Image.fromarray(np.clip(a, 0, 255).astype('uint8'))
        if n in CH:
            x, y, r = CH[n]; z = r * 5; box = (x - z, y - z, x + z, y + z); a0 = im.crop(box).resize((W, W))
            m = Image.new('L', im.size, 0); ImageDraw.Draw(m).ellipse((x - r * 1.35, y - r * .75, x + r * 1.35, y + r * .75), fill=255)
            m = np.asarray(m.filter(ImageFilter.GaussianBlur(r * .45)), float) / 255
            a = np.asarray(im, float); R, G, B = a[..., 0], a[..., 1], a[..., 2]
            skin = np.clip((R - 170) / 30, 0, 1) * np.clip((R - B - 8) / 14, 0, 1) * np.clip((G - 135) / 25, 0, 1)
            skin = np.asarray(Image.fromarray((skin * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(1)), float) / 255
            w = (m * skin * .62)[..., None]; lum = a.mean(2, keepdims=True) / 225
            im = Image.fromarray(np.clip(a * (1 - w) + np.array([168, 214, 236.]) * lum * w, 0, 255).astype('uint8'))
            tiles.append((n, a0, im.crop(box).resize((W, W))))
        im.save(O + 'p_' + n + '.png'); done.append(n)
if tiles:
    sh = Image.new('RGB', (W * min(6, len(tiles)), W * 2 * ((len(tiles) + 5) // 6)), 'white')
    for i, (n, a, b) in enumerate(tiles):
        sh.paste(a, (W * (i % 6), W * 2 * (i // 6))); sh.paste(b, (W * (i % 6), W * 2 * (i // 6) + W))
    sh.save(X + 'chin1230p.jpg', quality=92)
print('できた', done); print('待ち', wait)
