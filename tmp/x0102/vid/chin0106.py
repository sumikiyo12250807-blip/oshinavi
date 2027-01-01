# 1/6 お笑い（クジラ）の見本：あごの先だけ水色 0.44
import io, os
os.chdir('C:/Users/user/oshinavi')
s = io.open('tmp/x0101/vid/chin0105.py', encoding='utf-8').read()
exec(s[:s.index("a = go(")])
a = go('whale_owarai_0106_raw2.png', 'whale_owarai_0106_mihon1.png', [(335, 385), (355, 388), (375, 386), (392, 379), (406, 368), (416, 354)], (385, 372), (22, 7), -22, (250, 220, 450, 420), .44, 110)
r = Image.open(D + 'whale_owarai_0106_raw2.png').convert('RGB').crop((250, 220, 450, 420)).resize((800, 800), Image.LANCZOS)
h = Image.open(D + 'whale_owarai_0106_mihon1.png').convert('RGB')
z = Image.new('RGB', (2400, 800), 'white'); z.paste(r, (0, 0)); z.paste(a, (800, 0))
z.paste(h.crop((210, 330, 570, 570)).resize((800, 533), Image.LANCZOS), (1600, 0)); z.paste(h.resize((360, 240), Image.LANCZOS), (1600, 550))
z.save('tmp/x0102/vid/chin0106.png')
