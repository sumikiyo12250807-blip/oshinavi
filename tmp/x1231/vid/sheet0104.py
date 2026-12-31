# -*- coding: utf-8 -*-
# 届いた絵を1枚の一覧にする（読むだけ）：python -X utf8 sheet0104.py owarai|jpop [場面 ...]
import glob, os, sys
from PIL import Image, ImageDraw
D = 'C:/Users/user/Downloads/'
k = sys.argv[1]
P = {'owarai': 'hatsumode_owarai_0104_', 'jpop': 'mado_jpop_0104_'}[k]
F = sorted(f for f in glob.glob(D + P + 's0*_q*.png') if '(' not in f and (len(sys.argv) < 3 or any('_s' + a + '_' in f for a in sys.argv[2:])))
W, H = 624, 416
S = Image.new('RGB', (W * 3, H * ((len(F) + 2) // 3)))
for i, f in enumerate(F):
    m = Image.open(f).convert('RGB'); print(os.path.basename(f), m.size)
    m = m.resize((W, H)); ImageDraw.Draw(m).text((6, 6), os.path.basename(f)[len(P):-4], fill='red')
    S.paste(m, (i % 3 * W, i // 3 * H))
S.save('C:/Users/user/oshinavi/tmp/x1231/vid/z_sheet_%s.png' % k)
