# 12/31 第九：舞台の絵から9人だけを切り抜く（isnet-anime）→ cut/<k>_<記号>.png と、確かめ用の並べた絵
#  python cut_daiku.py owarai|jpop
import sys, os
import numpy as np, cv2, onnxruntime as ort
from PIL import Image
K = sys.argv[1]
SRC = 'C:/Users/user/Downloads/daiku_%s_1231_' % K
O = 'C:/Users/user/oshinavi/tmp/x1227/vid/cut/'
os.makedirs(O, exist_ok=True)
so = ort.SessionOptions(); so.intra_op_num_threads = 2
S = ort.InferenceSession('C:/Users/user/oshinavi/tmp/video/models/isnet-anime.onnx', so, providers=['CPUExecutionProvider'])
inp = S.get_inputs()[0].name
def net(a):                                            # a: h,w,3 → 0..1
    h, w = a.shape[:2]; s = 1024 / max(h, w); nh, nw = int(h * s), int(w * s)
    x = np.zeros((1024, 1024, 3), np.float32); oy, ox = (1024 - nh) // 2, (1024 - nw) // 2
    x[oy:oy + nh, ox:ox + nw] = cv2.resize(a, (nw, nh), interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC) / 255.
    m = S.run(None, {inp: x.transpose(2, 0, 1)[None]})[0][0, 0]
    return cv2.resize(m[oy:oy + nh, ox:ox + nw], (w, h), interpolation=cv2.INTER_LINEAR)
names = {'owarai': ['mihon1', 'a', 'd', 'e', 'f'], 'jpop': ['mihon1', 'a', 'b2', 'd2', 'e', 'f']}[K]
tiles = []
for n in names:
    im = Image.open(SRC + n + '.png').convert('RGB'); assert im.size == (1248, 832), im.size
    m = np.clip(net(np.asarray(im)), 0, 1)
    m = np.clip((m - .12) / .76, 0, 1)
    nb, lb, st, _ = cv2.connectedComponentsWithStats((m > .3).astype(np.uint8))   # 小さなかけら（紙吹雪・花火）は落とす
    ok = np.isin(lb, [i for i in range(1, nb) if st[i, 4] > 3000])
    m *= cv2.dilate(ok.astype(np.uint8), np.ones((7, 7), np.uint8))
    out = im.copy(); out.putalpha(Image.fromarray((m * 255).astype(np.uint8))); out.save(O + '%s_%s.png' % (K, n))
    t = Image.new('RGBA', im.size, (60, 220, 90, 255)); t.alpha_composite(out); tiles.append(t.convert('RGB').resize((936, 624)))
    print(n, '人の面積 %.3f' % (m > .5).mean(), 'かたまり', [int(st[i, 4]) for i in range(1, nb) if st[i, 4] > 3000])
sh = Image.new('RGB', (936 * 2, 624 * ((len(tiles) + 1) // 2)))
for i, t in enumerate(tiles): sh.paste(t, (936 * (i % 2), 624 * (i // 2)))
sh.save(O + 'sheet_%s.jpg' % K, quality=88)
