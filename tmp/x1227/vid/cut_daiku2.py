# 12/31 第九：切り抜きの直し＝1人ずつ寄って抜く＋人のいない背景との差で、壁の残りを消し・透けたドレスを埋める
#  python cut_daiku2.py owarai|jpop [絵の名前,…]  → cut/<k>_<名前>_v2.png・sheet2_<k>_<名前…>.jpg
import sys
import numpy as np, cv2, onnxruntime as ort
from PIL import Image
K = sys.argv[1]
SRC = 'C:/Users/user/Downloads/daiku_%s_1231_' % K
O = 'C:/Users/user/oshinavi/tmp/x1227/vid/cut/'
so = ort.SessionOptions(); so.intra_op_num_threads = 2
S = ort.InferenceSession('C:/Users/user/oshinavi/tmp/video/models/isnet-anime.onnx', so, providers=['CPUExecutionProvider'])
inp = S.get_inputs()[0].name
def net(a):
    h, w = a.shape[:2]; s = 1024 / max(h, w); nh, nw = int(h * s), int(w * s)
    x = np.zeros((1024, 1024, 3), np.float32); oy, ox = (1024 - nh) // 2, (1024 - nw) // 2
    x[oy:oy + nh, ox:ox + nw] = cv2.resize(a, (nw, nh), interpolation=cv2.INTER_CUBIC) / 255.
    m = S.run(None, {inp: x.transpose(2, 0, 1)[None]})[0][0, 0]
    return cv2.resize(m[oy:oy + nh, ox:ox + nw], (w, h), interpolation=cv2.INTER_LINEAR)
names = sys.argv[2].split(',') if len(sys.argv) > 2 else {'owarai': ['mihon1', 'a', 'd', 'e', 'f'], 'jpop': ['mihon1', 'a', 'b2', 'd2', 'e', 'f']}[K]
bg = np.asarray(Image.open(SRC + 'bg.png').convert('RGB')).astype(np.float32)
BOX = [(x - 165, 130, x + 165, 610) for x in (300, 510, 725, 945)] + [(x - 175, 365, x + 175, 805) for x in (205, 410, 620, 835, 1040)]
tiles = []
for n in names:
    im = Image.open(SRC + n + '.png').convert('RGB'); a = np.asarray(im)
    full = np.asarray(Image.open(O + '%s_%s.png' % (K, n)))[:, :, 3] / 255.
    cr = np.zeros(a.shape[:2], np.float32)
    for x0, y0, x1, y1 in BOX:
        x0, x1 = max(0, x0), min(a.shape[1], x1)
        m = np.clip((np.clip(net(a[y0:y1, x0:x1]), 0, 1) - .12) / .76, 0, 1)
        cr[y0:y1, x0:x1] = np.maximum(cr[y0:y1, x0:x1], m)
    df = np.abs(a.astype(np.float32) - bg).max(axis=2)
    near = cv2.blur(df, (9, 9))
    m = np.maximum(np.minimum(full, 1), cr)
    m = np.where(near < 14, 0, m)                                            # 背景と同じ所＝壁の残り
    core = cv2.morphologyEx((m > .5).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8))
    if K == 'jpop':                                                          # 白いドレス：背景と大きく違い、人のすぐ内側なら埋める
        fill = (near > 40) & (cv2.dilate((m > .5).astype(np.uint8), np.ones((31, 31), np.uint8)) > 0) & (a.min(axis=2) > 120)
        fill = cv2.morphologyEx(fill.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
        nb, lb, st, _ = cv2.connectedComponentsWithStats(fill)
        fill = np.isin(lb, [i for i in range(1, nb) if st[i, 4] > 400])
        m = np.maximum(m, cv2.GaussianBlur(fill.astype(np.float32), (3, 3), 0))
    nb, lb, st, _ = cv2.connectedComponentsWithStats((m > .3).astype(np.uint8))
    ok = np.isin(lb, [i for i in range(1, nb) if st[i, 4] > 2500])
    m = m * cv2.dilate(ok.astype(np.uint8), np.ones((5, 5), np.uint8))
    out = im.copy(); out.putalpha(Image.fromarray((np.clip(m, 0, 1) * 255).astype(np.uint8))); out.save(O + '%s_%s_v2.png' % (K, n))
    t = Image.new('RGBA', im.size, (60, 220, 90, 255)); t.alpha_composite(out); tiles.append(t.convert('RGB').resize((936, 624)))
    print(n, '面積 %.3f → %.3f' % ((full > .5).mean(), (m > .5).mean()))
sh = Image.new('RGB', (936 * 2, 624 * ((len(tiles) + 1) // 2)))
for i, t in enumerate(tiles): sh.paste(t, (936 * (i % 2), 624 * (i // 2)))
sh.save(O + 'sheet2_%s_%s.jpg' % (K, names[0]), quality=88)
