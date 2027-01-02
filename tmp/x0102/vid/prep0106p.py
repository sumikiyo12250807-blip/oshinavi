# 1/6 J-POP の下ごしらえ（python prep0106p.py）→ pics/p_sNN_q*.png：1248x832・あごの水色 0.50・最後の白い看板に oshinavi.jp → prep_chkp.png（あご）・prep_allp.png（全部）
import os
from PIL import Image
z_ = open('C:/Users/user/oshinavi/tmp/x1230/vid/prep0103.py', encoding='utf-8').read()
exec(z_[:z_.index("X = 'C:/Users")]); exec(z_[z_.index('def label('):z_.index("if __name__")])
X = 'C:/Users/user/oshinavi/tmp/x0102/vid/'; W_ = D + 'funk_jpop_0106_'; KS = ('q', 'q2', 'q3', 'q4', 'q5')
def J(bx, by, k=1.0): return ([(bx + a * k, by + b * k) for a, b in ((-30, -4), (-15, -1), (0, 0), (15, -3), (30, -9), (45, -17))], (bx + 2 * k, by - 9 * k), (24 * k, 7 * k), -12)
SC = ['v1', 't1', 'v2', 'v3', 's1', 'b1', 'd1', 's2', 't2', 'd2', 'b2', 's3', 'd3', 'k1', 'k2', 'a1', 'fin']
FIN = ['a2_q', 'a2n_q4', 'z_q', 'z_q2', 'z_q3']             # 最後の場面の5枚
# あごのいちばん下（x・y・大きさ）：1つなら全部の枚数に・None は見えない
CH = {'b2': (632, 318, .8), 'v3': (642, 360, .85), 't2': [(620, 514, 1.2), (618, 515, 1.2), (618, 516, 1.2)], 'd2': [(660, 389, 1), (660, 389, 1), (612, 390, .5)], 'fin': [(645, 510, 1), (650, 452, .9), (655, 411, .95), (650, 501, .9), (655, 411, .95)],
      's2': [(622, 321, .85), (577, 327, .8), (577, 327, .8)], 'a1': (652, 387, .7), 'v1': [None, None, (650, 520, 1.4)], 't1': [(632, 511, 1.2), (638, 504, 1.2), (628, 514, 1.3)], 'v2': (624, 325, .8), 's1': [(620, 327, .85), 'S2', 'S3'], 'b1': [(595, 319, .85), (595, 319, .85), (597, 320, .85)], 'd1': (629, 321, .85),
      'd3': (643, 410, .95), 's3': [(643, 357, .85), (625, 368, .85), (643, 357, .85)], 'k1': (647, 431, 1.1), 'k2': (657, 330, .8)}
SP = {'S2': ([(592, 240), (591, 252), (587, 266), (581, 278), (574, 288)], (572, 262), (14, 7), -60), 'S3': ([(601, 290), (600, 302), (594, 314), (586, 324), (578, 331)], (583, 311), (14, 7), -50)}
SIGN = {0: (624, 165, 100, 0), 1: (624, 165, 100, 0), 2: (628, 574, 86, 0), 3: (620, 182, 80, -1.45), 4: (509, 574, 48, 0)}                                                 # 看板の まん中x・y・字の大きさ・かたむき
g = Image.new('RGB', (9 * 200, 7 * 160)); ov = Image.new('RGB', (5 * 270, 17 * 180), 'white'); miss = []; n = 0
for s, nm in enumerate(SC, 1):
    for i in range(5 if nm == 'fin' else 3):
        fn = FIN[i] if nm == 'fin' else nm + '_' + KS[i]; p = W_ + fn + '.png'
        if not os.path.exists(p):                         # まだない絵＝仮の絵（動きを見るためだけ・書き出しの前に『まだない []』を確かめる）
            miss.append(fn); Image.open(W_ + 'v1_' + KS[i % 3] + '.png').convert('RGB').resize((1248, 832)).save(X + 'pics/p_s%02d_%s.png' % (s, KS[i])); continue
        im = Image.open(p).convert('RGB').resize((1248, 832), Image.LANCZOS); c = CH.get(nm); c = c[i] if isinstance(c, list) else c
        for q in (c if isinstance(c, set) else [c]):
            if not q: continue
            q = SP[q] if isinstance(q, str) else J(*q); im = chin(im, *q, .50, 170); x, y = q[1]; g.paste(im.crop((int(x - 60), int(y - 62), int(x + 60), int(y + 34))).resize((198, 158), Image.LANCZOS), (n % 9 * 200, n // 9 * 160)); n += 1
        if nm == 'fin' and SIGN.get(i): im = label(im, 'oshinavi.jp', *SIGN[i], (16, 60, 170))
        im.save(X + 'pics/p_s%02d_%s.png' % (s, KS[i])); ov.paste(im.resize((267, 178), Image.LANCZOS), (i * 270, (s - 1) * 180))
g.save(X + 'prep_chkp.png'); ov.save(X + 'prep_allp.png'); print('まだない', miss, 'あごがまだ', [k for k in SC if k not in CH])
