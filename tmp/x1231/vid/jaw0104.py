# あごの所を3倍に大きくして目盛りを付ける（読むだけ）：python jaw0104.py o s01:890:310 …
import sys
from PIL import Image, ImageDraw
D = 'C:/Users/user/Downloads/' + {'o': 'hatsumode_owarai_0104_', 'p': 'mado_jpop_0104_'}[sys.argv[1]]
A = sys.argv[2:]; G = Image.new('RGB', (4 * 480, 400 * ((len(A) + 3) // 4)))
for i, a in enumerate(A):
    n, x, y = a.split(':'); x, y = int(x), int(y); f = n if '_q' in n else n + '_q'
    m = Image.open(D + f + '.png').convert('RGB').crop((x - 80, y - 66, x + 80, y + 66)).resize((480, 396), Image.LANCZOS); d = ImageDraw.Draw(m)
    for v in range((x - 80) // 20 * 20 + 20, x + 80, 20): d.line(((v - x + 80) * 3, 0, (v - x + 80) * 3, 396), fill=(0, 0, 255) if v % 100 == 0 else (150, 150, 150)); d.text(((v - x + 80) * 3 + 2, 384), str(v), fill='black')
    for v in range((y - 66) // 20 * 20 + 20, y + 66, 20): d.line((0, (v - y + 66) * 3, 480, (v - y + 66) * 3), fill=(0, 0, 255) if v % 100 == 0 else (150, 150, 150)); d.text((2, (v - y + 66) * 3), str(v), fill='black')
    d.text((40, 4), f, fill='red'); G.paste(m, (i % 4 * 480, i // 4 * 400))
G.save('C:/Users/user/oshinavi/tmp/x1231/vid/z_jaw.png')
