# J-POP の同じ場面の3枚を並べる（cmp_p.png）：python cmp0106p.py v1 t1 …
import os, sys
from PIL import Image
D = 'C:/Users/user/Downloads/funk_jpop_0106_'; n = sys.argv[1:]; w, h = 640, 427
o = Image.new('RGB', (w * 3, h * len(n)), 'white')
for r, a in enumerate(n):
    for c, q in enumerate(('q', 'q2', 'q3')):
        f = f'{D}{a}_{q}.png'
        if os.path.exists(f): o.paste(Image.open(f).convert('RGB').resize((w - 4, h - 4), Image.LANCZOS), (c * w, r * h))
        else: print('ない', a, q)
o.save('C:/Users/user/oshinavi/tmp/x0102/vid/cmp_p.png')
