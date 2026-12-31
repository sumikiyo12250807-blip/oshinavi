# 見本2枚のあごの先だけ控えめに水色（12/28 の濃さ＝お笑い .44・J-POP .50）
import io
from PIL import Image
s = io.open('C:/Users/user/oshinavi/tmp/x1228/vid/chin9.py', encoding='utf-8').read()
exec(s[:s.index("a = go(")])
a = go('hatsumode_owarai_0104_mihon1.png', 'hatsumode_owarai_0104_mihon2.png', [(343, 377), (360, 377), (373, 374), (386, 367), (398, 358), (407, 348)], (380, 366), (21, 7), -24, (280, 220, 460, 400), .44, 130)
b = go('mado_jpop_0104_mihon1.png', 'mado_jpop_0104_mihon2.png', [(345, 398), (370, 407), (391, 410), (409, 409), (426, 405), (443, 394), (457, 382)], (405, 402), (27, 7), -6, (300, 220, 520, 440), .50, 170)
z = Image.new('RGB', (1800, 900)); z.paste(a, (0, 0)); z.paste(b, (900, 0)); z.save('C:/Users/user/oshinavi/tmp/x1231/vid/z_chin.png')
