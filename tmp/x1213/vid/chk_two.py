# -*- coding: utf-8 -*-
# 2枚の案を同じ見方で確かめて、濃い地の上で縦に並べる：python chk_two.py <png1> <png2> <out>
import sys, subprocess
from PIL import Image
sys.stdout.reconfigure(encoding='utf-8')
X = 'C:/Users/user/oshinavi/tmp/x1213/vid/'
for p in sys.argv[1:3]:
    r = subprocess.run([sys.executable, X + 'chk_img.py', p, '5'], capture_output=True, text=True, encoding='utf-8', errors='replace')
    print(r.stdout.strip())
ims = []
for p in sys.argv[1:3]:
    im = Image.open(p).convert('RGBA')
    bg = Image.new('RGBA', im.size, (20, 20, 40, 255))
    bg.alpha_composite(im)
    ims.append(bg.convert('RGB'))
out = Image.new('RGB', (ims[0].width, ims[0].height * 2))
out.paste(ims[0], (0, 0)); out.paste(ims[1], (0, ims[0].height))
out.thumbnail((1200, 1600))
out.save(sys.argv[3])
