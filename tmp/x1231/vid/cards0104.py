# 場面5 の白いカード7枚の位置と傾きを測って cards_p.json に書く
import json, cv2, numpy as np
from PIL import Image
D = 'C:/Users/user/Downloads/mado_jpop_0104_s05_'; X = 'C:/Users/user/oshinavi/tmp/x1231/vid/'
C = {'金': (.95, .8, .3)}; out = []
ORDER = ['武部聡志', '河口恭吾', 'ØMI', 'Luce\nTwinkle Wink☆', 'Arakezuri', 'タイトル\n未定', 'アイマイ！']   # 金・水・桃・紫・黄緑・橙・白（星の色ごとに同じ名前）
HUE = [23, 101, 172, 132, 38, 14, None]
for k in ('q', 'q2', 'q3'):
    im = np.asarray(Image.open(D + k + '.png').convert('RGB'))[:420]; hsv = cv2.cvtColor(im, cv2.COLOR_RGB2HSV)
    m = ((hsv[..., 1] < 34) & (hsv[..., 2] > 236)).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8))
    R = []
    for c in cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)[0]:
        if cv2.contourArea(c) < 2500: continue
        (x, y), (w, h), a = cv2.minAreaRect(c)
        if w < h: w, h, a = h, w, a - 90
        while a > 45: a -= 90
        while a < -45: a += 90
        g = hsv[int(max(0, y - h * 1.45)):int(y - h * .75), int(x - 45):int(x + 45)].reshape(-1, 3); s = g[(g[:, 1] > 50) & (g[:, 2] > 200)]
        R.append((x, y, w, h, a, int(np.median(s[:, 0])) if len(s) > 400 else -1, len(s)))
    R.sort(); print(k, len(R))
    for r in R: print('   ', [round(v, 1) for v in r])
    out.append(R)
json.dump([[list(map(float, r)) for r in R] for R in out], open(X + 'cards_raw.json', 'w'))
