# J-POP の見本を 1248x832 に・あごの水色（0.50）→ funk_jpop_0106_mihon1.png と確かめの z_chinp.png
from PIL import Image
z_ = open('C:/Users/user/oshinavi/tmp/x1230/vid/prep0103.py', encoding='utf-8').read(); exec(z_[:z_.index("X = 'C:/Users")])
im = Image.open('C:/Users/user/Downloads/Gemini_Generated_Image_8203123c4228e295.jpeg').convert('RGB').resize((1248, 832), Image.LANCZOS)
im = chin(im, [(592, 421), (616, 426), (645, 427), (669, 423), (688, 414)], (648, 418), (28, 8), -6, .50, 170)
im.save('C:/Users/user/Downloads/funk_jpop_0106_mihon1.png'); im.crop((540, 240, 760, 460)).resize((880, 880), Image.LANCZOS).save('C:/Users/user/oshinavi/tmp/x0102/vid/z_chinp.png'); print('ok')
