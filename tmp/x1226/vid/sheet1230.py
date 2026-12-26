# 届いた絵を場面ごとに3枚横に並べる： python sheet1230.py p|o s03 s04 … → tmp/x1226/vid/sheet_p.jpg
import os, sys
from PIL import Image
k = sys.argv[1]; pre = 'C:/Users/user/Downloads/' + {'p': 'kage_jpop_1230_', 'o': 'oshiire_owarai_1230_'}[k]
ss = sys.argv[2:]; W, H = 832, 555; sh = Image.new('RGB', (W * 3, H * len(ss)), 'white')
for r, s in enumerate(ss):
    for c, q in enumerate(('q', 'q2', 'q3')):
        f = pre + s + '_' + q + '.png'
        if os.path.exists(f): sh.paste(Image.open(f).convert('RGB').resize((W, H), Image.LANCZOS), (W * c, H * r))
sh.save('C:/Users/user/oshinavi/tmp/x1226/vid/sheet_%s.jpg' % k, quality=90)
