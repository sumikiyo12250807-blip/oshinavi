# -*- coding: utf-8 -*-
# J-POP 11枚目の画面の oshinavi.jp を拡大して綴りを見る
from PIL import Image
im = Image.open('C:/Users/user/Downloads/xmas_jpop_1224_s11.png')
im.crop((730, 580, 1060, 680)).resize((990, 300)).save('C:/Users/user/AppData/Local/Temp/claude/s/036324496822/scratchpad/zoom_s11.png')
print('ok')
