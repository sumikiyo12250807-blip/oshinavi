# 2枚だけ直す：紙の字を右へ（紙からはみ出した）・お笑い場面2 の1枚目のあごの水色を少し薄く
import re
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
X = 'C:/Users/user/oshinavi/tmp/x1228/vid/'; D = 'C:/Users/user/Downloads/shishi_owarai_0101_'
s = open(X + 'prep0101.py', encoding='utf-8').read(); exec(s[s.index('def word('):s.index('J = [')])
im = word(Image.open(D + 's07_q3.png').convert('RGB'), 531, 294, 156, -4, 0, (190, 40, 34)); im.save(X + 'pics/o_s07_q3.png')
a = np.array(Image.open(D + 's02_q.png').convert('RGB')).astype(np.float32)
m = np.zeros(a.shape[:2], np.float32); cv2.ellipse(m, (678, 347), (24, 13), 10, 0, 360, 1, -1); m = cv2.GaussianBlur(m, (0, 0), 5)
m *= np.clip((a[..., 2] - a[..., 0] + 30) / 30, 0, 1) * np.clip((a.mean(2) - 150) / 40, 0, 1)
b = Image.fromarray((a + (np.float32([246, 212, 196]) - a) * (m * .42)[..., None]).clip(0, 255).astype(np.uint8)); b.save(X + 'pics/o_s02_q.png')
g = Image.new('RGB', (1300, 520)); g.paste(im.crop((380, 220, 720, 475)).resize((690, 517), Image.LANCZOS)); g.paste(b.crop((620, 200, 820, 367)).resize((600, 500), Image.LANCZOS), (700, 0)); g.save(X + 'prep_chk2.jpg'); print('ok')
