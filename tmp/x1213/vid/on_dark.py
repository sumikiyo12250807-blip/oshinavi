# -*- coding: utf-8 -*-
# 透明の絵を濃い地と明るい地に重ねて、もやが無いか見る：python on_dark.py <png> <out>
import sys
from PIL import Image
im = Image.open(sys.argv[1]).convert('RGBA')
w, h = im.size
out = Image.new('RGB', (w, h * 2))
for i, c in enumerate(((20, 20, 40), (235, 235, 235))):
    bg = Image.new('RGBA', (w, h), c + (255,))
    bg.alpha_composite(im)
    out.paste(bg.convert('RGB'), (0, h * i))
out.thumbnail((1200, 1600))
out.save(sys.argv[2])
