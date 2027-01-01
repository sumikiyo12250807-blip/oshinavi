# すちこ「推しナビで見るのボタンの姐さんを消して ボタンだけにして」＝元の絵からキャラを外し、手で隠れていたふちを描き足す
# 元の img/btn_oshinavi_matsuko.png は残す → 新しい絵 img/btn_oshinavi_see.png
import numpy as np, cv2
from PIL import Image
S = 'C:/Users/user/AppData/Local/Temp/claude/s/509749287579/scratchpad/'
a = np.array(Image.open('img/btn_oshinavi_matsuko.png').convert('RGBA')).astype(float); H, W = a.shape[:2]
def pl(p, x): return np.interp(x, [q[0] for q in p], [q[1] for q in p])
def sm(v, s): return cv2.GaussianBlur(v.reshape(1, -1).astype(np.float64), (0, 0), s, borderType=cv2.BORDER_REPLICATE).ravel()
X = np.arange(W)
T = [(28, 226), (40, 218.5), (50, 213.8), (60, 210), (75, 205.8), (90, 202.4), (120, 197.3), (150, 192.8), (180, 188.5), (210, 184.3), (240, 179.8), (270, 176.2), (300, 173.4), (330, 171), (370, 169.6), (410, 167.8), (440, 166.8)]
G = [(28, 229), (35, 232), (40, 229), (50, 222), (60, 217), (70, 213), (90, 207.5), (100, 205), (120, 204), (150, 201), (156, 202), (164, 206), (175, 208), (182, 207), (190, 208), (198, 206), (203, 201), (208, 198), (224, 194), (239, 191), (247, 192), (252, 198), (258, 199), (264, 196), (269, 191), (275, 192), (283, 188), (290, 183), (305, 177), (311, 175), (330, 173), (440, 169)]
top = sm(pl(T, X), 4); good = np.maximum(pl(G, X), top + 2)
b = a.copy(); R0, R1 = 28, 440
# 1) 隠れていた所：下の良い色と、ふちの青をつなぐ（下の色は横にならす＝縦の筋を出さない）
anc = np.array([a[int(np.ceil(good[x])) + 1, x, :3] for x in X]); anc = np.stack([sm(anc[:, c], 5) for c in range(3)], 1)
RIM = np.array([8, 52, 226.]); CY = np.array([40, 205, 255.])
for x in range(R0, R1):
    for y in range(int(top[x]) - 2, int(np.ceil(good[x])) + 3):
        dep = y + .5 - top[x]; k = np.clip((dep - 1) / 5, 0, 1); col = RIM * (1 - k) + anc[x] * k
        c = np.exp(-((dep - 4.6) / 1.5) ** 2) * .75 * np.clip((x - 28) / 12, 0, 1) * np.clip((345 - x) / 50, 0, 1)
        col = col * (1 - c) + CY * c
        m = np.clip((good[x] + 2 - y) / 3, 0, 1); b[y, x, :3] = col * m + a[y, x, :3] * (1 - m); b[y, x, 3] = 255
# 2) ふちより上は透明に（なめらかに）
for x in range(0, R1):
    t = top[x] if x >= R0 else 226
    for y in range(0, int(t) + 2):
        cov = np.clip(y + 1 - t, 0, 1)
        if x >= R0: b[y, x, 3] = 255 * cov
        elif y < 226: b[y, x, 3] = 0
b[:150, :, 3] = 0
o = Image.fromarray(b.round().clip(0, 255).astype(np.uint8), 'RGBA'); ys = np.where(b[..., 3].max(1) > 0)[0]
o = o.crop((0, ys.min(), W, ys.max() + 1)); o.save('img/btn_oshinavi_see.png', optimize=True); print(o.size)
h = o.height; v = Image.new('RGB', (W * 2, h * 3 + 60), (17, 17, 17)); v.paste((255, 255, 255), (0, h * 2 + 40, W * 2, h * 3 + 60))
big = o.resize((W * 2, h * 2), Image.LANCZOS); v.paste(big, (0, 10), big); v.paste(o, (20, h * 2 + 50), o); q = o.resize((360, round(h / 2)), Image.LANCZOS); v.paste(q, (800, h * 2 + 90), q); v.save(S + 'btn_see.png')
