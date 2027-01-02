# 1/6 クジラの下ごしらえ・20場面版（python prep0106b.py）→ pics/o_sNN_q*.png：あごの水色・切り取り・左右の反転・看板に oshinavi.jp
import os
from PIL import Image
z_ = open('C:/Users/user/oshinavi/tmp/x1230/vid/prep0103.py', encoding='utf-8').read()
exec(z_[:z_.index("X = 'C:/Users")]); exec(z_[z_.index('def label('):z_.index("if __name__")])
X = 'C:/Users/user/oshinavi/tmp/x0102/vid/'; W_ = D + 'whale_owarai_0106_'; KS = ('q', 'q2', 'q3', 'q4', 'q5', 'q6', 'q7')
def J(bx, by, k=1.0): return ([(bx + a * k, by + b * k) for a, b in ((-30, -4), (-15, -1), (0, 0), (15, -3), (30, -9), (45, -17))], (bx + 2 * k, by - 9 * k), (24 * k, 7 * k), -12)
A = J(365, 402); T = J(400, 437, .8); BIG = ([(377, 432), (390, 436), (403, 437), (418, 434), (433, 425), (443, 413)], (410, 428), (24, 7), -12)
S04 = ([(335, 385), (355, 388), (375, 386), (392, 379), (406, 368), (416, 354)], (385, 372), (22, 7), -22)
S2 = ([(382, 362), (389, 364), (396, 365), (405, 363), (412, 359), (417, 353)], (399, 360), (14, 4), -12); S6 = ([(375, 427), (388, 431), (400, 433), (412, 431), (424, 425), (435, 414)], (408, 424), (24, 7), -12)
S7 = ([(287, 587), (293, 589), (299, 589), (306, 586), (312, 581)], (301, 584), (11, 4), -12); S8 = ([(350, 429), (362, 433), (375, 434), (387, 432), (399, 425), (410, 415)], (383, 425), (24, 7), -12); S9 = ([(343, 531), (357, 535), (370, 536), (384, 534), (397, 526), (409, 515)], (378, 527), (24, 7), -12)
S3R = ([(502, 437), (514, 441), (527, 442), (541, 440), (555, 433), (567, 422)], (534, 434), (24, 7), -10)
q3 = lambda n: [n + '_q', n + '_q2', n + '_q3']
# 場面: (絵の名前, あご（1つ or 枚ごと）, 切り取り（左・上・幅）, 左右の反転)
L = {1: (q3('s01r'), None, None, 0), 2: (['s03_q', 's03r_q3'], [BIG, S3R], None, 0), 3: (q3('n01r'), A, None, 0), 4: (['raw2', 's04_q3'], [None, S04], None, 0),
     5: (q3('n02x'), T, (225, 60, 1020), 0), 6: (['n07x_q', 'n07x_q3'], J(400, 517, 1.45), None, 0), 7: (q3('n03x'), J(432, 388, .8), (225, 130, 960), 1), 8: (q3('n04x'), J(355, 383, .8), (165, 0, 1080), 0),
     9: (q3('n05x'), T, (225, 150, 960), 1), 10: (q3('n06x'), [J(396, 384, .8), J(396, 384, .8), J(380, 382, .5)], (225, 100, 1020), 0), 11: (['s02_q', 's02_q3'], S2, None, 0), 12: (['n08_q', 'n08_q3'], A, None, 0),
     13: (q3('s05b'), S9, None, 0), 14: (q3('n09'), A, None, 1), 15: (q3('s06'), S6, None, 0), 16: (q3('n10'), A, None, 0), 17: (q3('n11'), A, None, 1), 18: (q3('s07'), S7, None, 0), 19: (q3('n12'), A, None, 0), 20: (['s08_' + k for k in KS], S8, None, 0)}
g = Image.new('RGB', (10 * 190, 8 * 150)); ov = Image.new('RGB', (7 * 270, 20 * 180), 'white'); miss = []; n = 0
for s, (ns, ch, cr, fl) in L.items():
    for i, nm in enumerate(ns):
        p = W_ + nm + '.png'
        if not os.path.exists(p): miss.append(nm); p = W_ + ns[0] + '.png'
        im = Image.open(p).convert('RGB'); assert im.size == (1248, 832), (nm, im.size); c = ch[i] if isinstance(ch, list) else ch
        if c:
            im = chin(im, *c, .44, 110); x, y = c[1]
            if i in (0, 2) or s in (2, 4, 6): g.paste(im.crop((int(x - 64), int(y - 66), int(x + 64), int(y + 34))).resize((188, 147), Image.LANCZOS), (n % 10 * 190, n // 10 * 150)); n += 1
        if cr: a, b, w = cr; h = round(w * 832 / 1248); assert a + w <= 1248 and b + h <= 832, s; im = im.crop((a, b, a + w, b + h)).resize((1248, 832), Image.LANCZOS)
        if fl: im = im.transpose(Image.FLIP_LEFT_RIGHT)
        if s == 20: im = label(im, 'oshinavi.jp', 1033, 505, 34, 0, (16, 44, 100))
        im.save(X + 'pics/o_s%02d_%s.png' % (s, KS[i])); ov.paste(im.resize((267, 178), Image.LANCZOS), (i * 270, (s - 1) * 180))
g.save(X + 'prep_chk.png'); ov.save(X + 'prep_all.png'); print('ok 絵', sum(len(v[0]) for v in L.values()), 'まだない', miss)
