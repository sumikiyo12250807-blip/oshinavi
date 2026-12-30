# 見本2枚のあごの先だけ控えめに水色（chin9.py の go と同じ・12/28 すちこ「このぐらいの水色でオッケー」＝お笑い .44・J-POP .50）
import io
from PIL import Image
s = io.open('C:/Users/user/oshinavi/tmp/x1228/vid/chin9.py', encoding='utf-8').read()
exec(s[:s.index("a = go(")])
a = go('kadomatsu_owarai_0103_mihon1.png', 'kadomatsu_owarai_0103_mihon2.png', [(405, 381), (420, 381), (438, 378), (452, 374), (463, 366), (471, 355)], (446, 370), (22, 7), -18, (340, 220, 520, 400), .44, 130)
b = go('hane_jpop_0103_mihon1.png', 'hane_jpop_0103_mihon2.png', [(400, 340), (420, 345), (440, 347), (456, 345), (470, 340), (481, 332), (489, 324)], (451, 339), (25, 7), -6, (340, 170, 540, 370), .50, 130)
z = Image.new('RGB', (1800, 900)); z.paste(a, (0, 0)); z.paste(b, (900, 0)); z.save('C:/Users/user/oshinavi/tmp/x1230/vid/z_chin.png')
