# 12/31 第九：切り抜きの仕上げ → layer/<k>_<名前>.png（1248x832）と bg。J-POP は背景との差で消えた穴を埋め、後ろの子のドレスはほかのコマの形で補う
import sys
import numpy as np, cv2
from PIL import Image
K = sys.argv[1]
SRC = 'C:/Users/user/Downloads/daiku_%s_1231_' % K
O = 'C:/Users/user/oshinavi/tmp/x1227/vid/cut/'
names = {'owarai': ['mihon1', 'a', 'd', 'e', 'f'], 'jpop': ['mihon1', 'a', 'b2', 'd2', 'e', 'f']}[K]
A = {n: np.asarray(Image.open(O + '%s_%s_v2.png' % (K, n)))[:, :, 3].astype(np.float32) / 255 for n in names}
V1 = {n: np.asarray(Image.open(O + '%s_%s.png' % (K, n)))[:, :, 3].astype(np.float32) / 255 for n in names}
REG = {'owarai': [('a', 885, 375, 995, 562)], 'jpop': [('mihon1', 890, 385, 1000, 562), ('mihon1', 262, 385, 370, 562)]}[K]
el = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n))
tiles = []
for n in names:
    m = A[n].copy()
    if K == 'jpop': m = np.maximum(m, V1[n])
    for s, x0, y0, x1, y1 in REG:
        m[y0:y1, x0:x1] = np.maximum(m[y0:y1, x0:x1], A[s][y0:y1, x0:x1])
    b = (m > .5).astype(np.uint8)
    op = cv2.morphologyEx(b, cv2.MORPH_OPEN, el(7))                 # 細い線の残りを落とす
    m *= cv2.dilate(op, el(5))
    inv = (m < .5).astype(np.uint8); nb, lb, st, _ = cv2.connectedComponentsWithStats(inv)   # 人の中の小さな穴
    for i in range(1, nb):
        if st[i, 4] < 900: m[lb == i] = 1
    nb, lb, st, _ = cv2.connectedComponentsWithStats((m > .3).astype(np.uint8))
    m *= np.isin(lb, [i for i in range(1, nb) if st[i, 4] > 4000])
    m = cv2.GaussianBlur(m, (3, 3), 0)
    im = Image.open(SRC + n + '.png').convert('RGB'); out = im.copy(); out.putalpha(Image.fromarray((np.clip(m, 0, 1) * 255).astype(np.uint8)))
    out.save(O + 'L_%s_%s.png' % (K, n))
    t = Image.new('RGBA', im.size, (60, 220, 90, 255)); t.alpha_composite(out); tiles.append(t.convert('RGB').resize((780, 520)))
sh = Image.new('RGB', (780 * 2, 520 * ((len(tiles) + 1) // 2)))
for i, t in enumerate(tiles): sh.paste(t, (780 * (i % 2), 520 * (i // 2)))
sh.save(O + 'sheet3_%s.jpg' % K, quality=88); print('ok', K)
