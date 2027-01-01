# ボタンの絵の形を測る（読むだけ）：列ごとの不透明な範囲・手のあたりを大きく
import sys
import numpy as np
from PIL import Image
sys.stdout.reconfigure(encoding='utf-8')
S = 'C:/Users/user/AppData/Local/Temp/claude/s/509749287579/scratchpad/'
im = Image.open('img/btn_oshinavi_matsuko.png').convert('RGBA'); a = np.array(im); print(im.size)
for x in range(0, im.width, 20):
    y = np.where(a[:, x, 3] > 128)[0]; print(x, (y.min(), y.max()) if len(y) else None, end=' | ')
bg = Image.new('RGBA', im.size, (17, 17, 17, 255)); bg.alpha_composite(im)
bg.crop((0, 130, 480, 366)).resize((1440, 708), Image.LANCZOS).convert('RGB').save(S + 'btn_zoom.png')
try:
    import cv2; print('\ncv2', cv2.__version__)
except ImportError: print('\ncv2 なし')
