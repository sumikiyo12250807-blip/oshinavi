# J-POP のあごの目盛り：python jaw0106p.py 名前:x:y …（1248x832 に直した座標・140px 角を3倍）→ z_jawp.png
import sys
from PIL import Image, ImageDraw
D = 'C:/Users/user/Downloads/funk_jpop_0106_'; A = [a.split(':') for a in sys.argv[1:]]; C = 6; g = Image.new('RGB', (C * 318, -(-len(A) // C) * 318))
for n, (nm, x, y) in enumerate(A):
    x, y = int(x), int(y); im = Image.open(D + nm + '.png').convert('RGB').resize((1248, 832), Image.LANCZOS); r = 52; m = im.crop((x - r, y - r, x + r, y + r)).resize((312, 312), Image.LANCZOS); d = ImageDraw.Draw(m)
    for v in range((x - r) // 10 * 10 + 10, x + r, 10): d.line(((v - x + r) * 3, 0, (v - x + r) * 3, 312), fill=(0, 0, 255) if v % 50 == 0 else (170, 170, 170))
    for v in range((y - r) // 10 * 10 + 10, y + r, 10): d.line((0, (v - y + r) * 3, 312, (v - y + r) * 3), fill=(0, 0, 255) if v % 50 == 0 else (170, 170, 170))
    for v in range((x - r) // 20 * 20 + 20, x + r, 20): d.text(((v - x + r) * 3 + 1, 300), str(v), fill='black')
    for v in range((y - r) // 20 * 20 + 20, y + r, 20): d.text((1, (v - y + r) * 3), str(v), fill='black')
    d.text((40, 3), nm, fill='red'); g.paste(m, (n % C * 318, n // C * 318))
g.save('C:/Users/user/oshinavi/tmp/x0102/vid/z_jawp.png')
