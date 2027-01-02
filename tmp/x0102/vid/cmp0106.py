# 同じ場面の3枚（q・q2・q3）を横に並べて見比べる：python cmp0106.py s01 s02 s05
import os, sys
from PIL import Image
D = 'C:/Users/user/Downloads/whale_owarai_0106_'; A = sys.argv[1:]; z = Image.new('RGB', (3 * 640, 430 * len(A)), 'white')
for j, s in enumerate(A):
    for i, k in enumerate(('q', 'q2', 'q3')):
        p = D + s + '_' + k + '.png'
        if os.path.exists(p): z.paste(Image.open(p).convert('RGB').resize((636, 424), Image.LANCZOS), (i * 640, j * 430))
        else: print('ない', s, k)
z.save('C:/Users/user/oshinavi/tmp/x0102/vid/cmp.png')
