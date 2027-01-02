# 1/6 クジラの下ごしらえ（python prep0106.py）→ pics/o_sNN_q*.png：あごの水色・駅名の板に oshinavi.jp。s09＝窓の外から見た s05b
import os
from PIL import Image
z_ = open('C:/Users/user/oshinavi/tmp/x1230/vid/prep0103.py', encoding='utf-8').read()
exec(z_[:z_.index("X = 'C:/Users")]); exec(z_[z_.index('def label('):z_.index("if __name__")])
X = 'C:/Users/user/oshinavi/tmp/x0102/vid/'; os.makedirs(X + 'pics', exist_ok=True); W_ = D + 'whale_owarai_0106_'; KS = ('q', 'q2', 'q3')
F = {(3, 1): 's03_q', (3, 2): 's03r_q3', (4, 0): 'raw2', (4, 1): 'raw2'}
BIG = ([(377, 432), (390, 436), (403, 437), (418, 434), (433, 425), (443, 413)], (410, 428), (24, 7), -12)
CH = {2: ([(382, 362), (389, 364), (396, 365), (405, 363), (412, 359), (417, 353)], (399, 360), (14, 4), -12), 3: BIG, 5: BIG, (3, 2): ([(502, 437), (514, 441), (527, 442), (541, 440), (555, 433), (567, 422)], (534, 434), (24, 7), -10),
      4: ([(335, 385), (355, 388), (375, 386), (392, 379), (406, 368), (416, 354)], (385, 372), (22, 7), -22), 6: ([(375, 427), (388, 431), (400, 433), (412, 431), (424, 425), (435, 414)], (408, 424), (24, 7), -12),
      7: ([(287, 587), (293, 589), (299, 589), (306, 586), (312, 581)], (301, 584), (11, 4), -12), 8: ([(350, 429), (362, 433), (375, 434), (387, 432), (399, 425), (410, 415)], (383, 425), (24, 7), -12), 9: ([(343, 531), (357, 535), (370, 536), (384, 534), (397, 526), (409, 515)], (378, 527), (24, 7), -12)}
g = Image.new('RGB', (9 * 210, 3 * 180)); miss = []
for s in range(1, 10):
    for i, k in enumerate(KS):
        p = W_ + F.get((s, i), ('s05b' if s == 9 else 's%02d' % s) + '_' + k) + '.png'
        if not os.path.exists(p): miss.append(p[-12:]); p = W_ + ('s05b' if s == 9 else 's%02d' % s) + '_q.png'
        im = Image.open(p).convert('RGB'); assert im.size == (1248, 832), im.size; c = CH.get((s, i), CH.get(s))
        if c: im = chin(im, *c, .44, 110)
        if s == 8: im = label(im, 'oshinavi.jp', 1033, 505, 34, 0, (16, 44, 100))
        im.save(X + 'pics/o_s%02d_%s.png' % (s, k)); x, y = c[1] if c else (624, 400)
        if s == 8 and i == 1: g.paste(im.crop((880, 380, 1190, 640)).resize((208, 174)), (0, 180))
        g.paste(im.crop((x - 70, y - 80, x + 70, y + 36)).resize((208, 174), Image.LANCZOS), ((s - 1) * 210, i * 180)) if c else None
g.save(X + 'prep_chk.png'); print('ok まだない絵', miss)
