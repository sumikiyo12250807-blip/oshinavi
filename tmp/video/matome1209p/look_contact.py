# -*- coding: utf-8 -*-
# contact_a1..5 を縦に1枚へ（元の大きさのまま・見る用）
import sys
from PIL import Image
D = sys.argv[1]
ims = [Image.open(D + 'contact_a%d.png' % n) for n in range(1, 6)]
W = max(i.width for i in ims); H = sum(i.height for i in ims)
sh = Image.new('RGB', (W, H), (14, 30, 48))
y = 0
for i in ims:
    sh.paste(i, (0, y)); y += i.height
sh.save(D + 'contact_all.png')
print(sh.size)
