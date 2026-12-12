import sys
from PIL import Image
p, out = sys.argv[1], sys.argv[2]
im = Image.open(p).convert('RGBA')
bg = Image.new('RGBA', im.size, (20, 30, 90, 255))
bg.alpha_composite(im)
a = im.split()[3]
# もやの場所を赤で示す（α 1〜60）
m = a.point(lambda v: 255 if 0 < v <= 60 else 0)
red = Image.new('RGBA', im.size, (255, 0, 0, 255))
show = bg.copy()
show.paste(red, mask=m)
w, h = im.size
s = Image.new('RGBA', (w, h * 2))
s.paste(bg, (0, 0)); s.paste(show, (0, h))
s.convert('RGB').resize((w // 2, h)).save(out)
print('saved', out)
