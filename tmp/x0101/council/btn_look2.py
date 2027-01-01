# ボタンのふちを大きく見る（読むだけ）：目盛りつき
from PIL import Image, ImageDraw
S = 'C:/Users/user/AppData/Local/Temp/claude/s/509749287579/scratchpad/'
im = Image.open('img/btn_oshinavi_matsuko.png').convert('RGBA')
bg = Image.new('RGBA', im.size, (17, 17, 17, 255)); bg.alpha_composite(im)
for k, x0 in (('a', 0), ('b', 150), ('c', 280)):
    Z = 9; c = bg.crop((x0, 155, x0 + 160, 245)).resize((160 * Z, 90 * Z), Image.LANCZOS).convert('RGB'); d = ImageDraw.Draw(c)
    for x in range(0, 160, 10): d.line([(x * Z, 0), (x * Z, 90 * Z)], fill=(255, 255, 0) if x % 50 == 0 else (110, 110, 110)); d.text((x * Z + 2, 2), str(x0 + x), fill='yellow')
    for y in range(5, 90, 10): d.line([(0, y * Z), (160 * Z, y * Z)], fill=(110, 110, 110)); d.text((2, y * Z), str(155 + y), fill='yellow')
    c.save(f'{S}edge_{k}.png')
