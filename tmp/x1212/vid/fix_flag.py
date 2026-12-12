# 校庭の背景：左の万国旗の3枚目（旭日旗に見える）をドイツの旗（黒・赤・金の横じま）に塗り替える＝おっちゃんの描き直しが来なかった時の控え
from PIL import Image, ImageDraw, ImageFilter
src = 'C:/Users/user/Downloads/bg_ochan_1216_jpop.png'
im = Image.open(src).convert('RGB')
x0, y0, x1, y1 = 144, 240, 197, 287
# まわりの空で一度消してから旗を描く
sky = im.crop((x0, y1 + 4, x1, y1 + 4 + (y1 - y0)))
im.paste(sky, (x0, y0))
d = ImageDraw.Draw(im)
fx0, fy0, fx1, fy1 = 146, 243, 195, 284
h = (fy1 - fy0) / 3
for k, col in enumerate([(25, 25, 25), (215, 30, 35), (250, 200, 30)]):
    d.rectangle((fx0, fy0 + h * k, fx1, fy0 + h * (k + 1)), fill=col)
d.line((fx0, fy0, fx1, fy0), fill=(240, 240, 240), width=2)
out = 'C:/Users/user/Downloads/bg_ochan_1216_jpop_fixed.png'
im.save(out)
im.crop((0, 180, 420, 320)).resize((840, 280)).save('C:/Users/user/oshinavi/tmp/x1212/vid/flag_fixed_crop.png')
print('ok', out)
